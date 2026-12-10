"""Carga una base local de demostración para el Dashboard operativo (600 pedidos desde 2024 + 4 conversaciones).

Uso:
    python -m internal.cargar_demo_dashboard --limpiar
    python -m internal.cargar_demo_dashboard --limpiar --ordenes 600 --semilla 42

Características:
- Usa exclusivamente productos de `data_example/catalogo_test.csv` y salones ficticios (sin PII ni teléfonos reales).
- Marca todas las órdenes demo con `sheets_synced=True` para no volcarlas en Google Sheet 2.
- Marca `stock_applied=True` en órdenes históricas para no agotar stock durante pruebas en vivo por Telegram.
- Permite seguir cargando pedidos reales por encima (autoincremento de SQLite: `ORD-0601`, `ORD-0602`…).
- Rechaza ejecutarse si `APP_ENV == "production"`.
"""

import argparse
import csv
import random
import sqlite3
from collections import Counter
from datetime import UTC, datetime, timedelta
from decimal import Decimal
from pathlib import Path
from zoneinfo import ZoneInfo

from langchain_core.messages import AIMessage, HumanMessage
from sqlalchemy import delete, func, select

from internal.agent import norma_agent
from internal.config import get_settings
from internal.database.connection import SessionLocal, init_db
from internal.database.models import (
    ConversationRecord,
    DraftRecord,
    OrderEventRecord,
    OrderItemRecord,
    OrderLeftoverRecord,
    OrderRecord,
    ProcessedMessageRecord,
)
from internal.schemas.order_schema import DraftStatus, OrderStatus, descuento

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CATALOG = ROOT_DIR / "data_example" / "catalogo_test.csv"
AR_TZ = ZoneInfo("America/Argentina/Buenos_Aires")
DEMO_ORDER_PREFIX = "DEMO-"
DEMO_CONV_CUSTOMER_IDS = (
    "telegram:demo-salon-aurora-01",
    "telegram:demo-salon-brisa-02",
    "telegram:demo-salon-cielo-03",
    "telegram:demo-salon-duna-04",
)

SALONES_TELEGRAM = [
    ("telegram:salon-aurora-01", "Salón Aurora"),
    ("telegram:salon-brisa-02", "Estudio Brisa"),
    ("telegram:salon-cielo-03", "Peluquería Cielo"),
    ("telegram:salon-duna-04", "Salón Duna"),
    ("telegram:salon-estilo-05", "Estilo Urbano"),
    ("telegram:salon-faro-06", "Faro Hair Studio"),
    ("telegram:salon-gala-07", "Gala Peluquería"),
    ("telegram:salon-horizonte-08", "Salón Horizonte"),
    ("telegram:salon-iris-09", "Iris Beauty"),
    ("telegram:salon-jade-10", "Jade Hair"),
    ("telegram:salon-kora-11", "Kora Studio"),
    ("telegram:salon-lumen-12", "Lumen Peluquería"),
    ("telegram:salon-marfil-13", "Salón Marfil"),
    ("telegram:salon-nube-14", "Estudio Nube"),
    ("telegram:salon-oasis-15", "Oasis Hair"),
    ("telegram:salon-prisma-16", "Prisma Color"),
]

SALONES_WEB = [
    ("web:salon-rio-17", "Salón Río"),
    ("web:salon-sol-18", "Sol Peluquería"),
    ("web:salon-terra-19", "Terra Studio"),
    ("web:salon-vela-20", "Vela Hair"),
    ("web:salon-zenit-21", "Zénit Salón"),
    ("web:salon-alba-22", "Alba Estética"),
]

NOTAS_EJEMPLO = [
    None,
    None,
    None,
    None,
    "Retira por depósito a la tarde",
    "Envío por expreso habitual",
    "Entregar de lunes a viernes de 9 a 16",
    "Confirmar disponibilidad de tonos al armar",
]


def _leer_catalogo_csv(ruta: Path) -> list[dict]:
    with ruta.open(encoding="utf-8", newline="") as f:
        return [
            {
                "sku": r["sku"].strip(),
                "nombre": r["nombre"].strip(),
                "marca": (r.get("marca") or "").strip() or None,
                "presentacion": (r.get("presentacion") or "").strip() or None,
                "categoria": (r.get("categoria") or "").strip() or None,
                "precio": Decimal(str(r["precio"]).strip()),
                "stock": int(r.get("stock") or 0),
            }
            for r in csv.DictReader(f)
        ]


def _generar_fechas(cantidad: int, ahora: datetime, rng: random.Random) -> list[datetime]:
    """Genera fechas desde 2024-01-05 hasta hoy con crecimiento anual suave y buena cobertura reciente."""
    if cantidad <= 0:
        return []
    hoy_n = min(5, max(1, cantidad // 15))
    ayer_n = min(4, cantidad // 20)
    sem_n = min(15, cantidad // 10)
    mes_n = min(36, cantidad // 6)
    hist_n = max(0, cantidad - hoy_n - ayer_n - sem_n - mes_n)

    fechas: list[datetime] = []
    ahora_ar = ahora.astimezone(AR_TZ)
    inicio_hoy_ar = ahora_ar.replace(hour=0, minute=0, second=0, microsecond=0)
    ventana_hoy_seg = max(60, int((ahora_ar - inicio_hoy_ar).total_seconds()))
    for _ in range(hoy_n):
        delta_seg = rng.randint(1, ventana_hoy_seg)
        fechas.append((ahora_ar - timedelta(seconds=delta_seg)).astimezone(UTC))

    for _ in range(ayer_n):
        base = ahora - timedelta(days=1)
        fechas.append(base.replace(hour=rng.randint(9, 19), minute=rng.randint(0, 59), second=0, microsecond=0))

    for _ in range(sem_n):
        base = ahora - timedelta(days=rng.randint(2, 7))
        fechas.append(base.replace(hour=rng.randint(9, 19), minute=rng.randint(0, 59), second=0, microsecond=0))

    for _ in range(mes_n):
        base = ahora - timedelta(days=rng.randint(8, 30))
        fechas.append(base.replace(hour=rng.randint(9, 19), minute=rng.randint(0, 59), second=0, microsecond=0))

    inicio_hist = datetime(2024, 1, 5, 10, 0, tzinfo=UTC)
    fin_hist = max(inicio_hist + timedelta(days=1), ahora - timedelta(days=31))
    total_dias = max(1, (fin_hist - inicio_hist).days)
    for _ in range(hist_n):
        # Sesgo cuadrático suave: crecimiento orgánico de pedidos 2024 -> 2025 -> 2026
        u = rng.random() ** 0.72
        dia = inicio_hist + timedelta(days=int(u * total_dias))
        fechas.append(dia.replace(hour=rng.randint(9, 19), minute=rng.randint(0, 59), second=0, microsecond=0))

    fechas.sort()
    return fechas


def _estado_para_fecha(fecha: datetime, ahora: datetime, rng: random.Random) -> tuple[str, bool]:
    """Devuelve (status, stock_applied). Históricas van con stock_applied=True para no agotar stock en vivo."""
    antiguedad_dias = (ahora - fecha).total_seconds() / 86400
    if antiguedad_dias < 1:
        st = rng.choices(
            [
                OrderStatus.RECEIVED.value,
                OrderStatus.PREPARED.value,
                OrderStatus.DISPATCHED.value,
                OrderStatus.DELIVERED.value,
            ],
            weights=[45, 25, 15, 15],
        )[0]
        return st, st in (OrderStatus.DISPATCHED.value, OrderStatus.DELIVERED.value)
    if antiguedad_dias < 3:
        st = rng.choices(
            [
                OrderStatus.PREPARED.value,
                OrderStatus.DISPATCHED.value,
                OrderStatus.PICKED_UP.value,
                OrderStatus.DELIVERED.value,
            ],
            weights=[15, 30, 20, 35],
        )[0]
        return st, st != OrderStatus.PREPARED.value
    # Históricas (> 3 días)
    st = rng.choices(
        [
            OrderStatus.DELIVERED.value,
            OrderStatus.PICKED_UP.value,
            OrderStatus.DISPATCHED.value,
            OrderStatus.CANCELLED.value,
        ],
        weights=[74, 14, 7, 5],
    )[0]
    return st, True


def _limpiar_checkpoints_sql(cp_path: Path) -> None:
    """Limpia las tablas de checkpoints.db vía SQL si el archivo está abierto por otro proceso (ej. bot en Windows)."""
    if not cp_path.is_file():
        return
    with sqlite3.connect(str(cp_path), timeout=5.0) as conn:
        tablas = [
            row[0]
            for row in conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
            ).fetchall()
        ]
        for tabla in tablas:
            conn.execute(f'DELETE FROM "{tabla}"')
        conn.commit()


def _limpiar_base_y_checkpoints() -> None:
    with SessionLocal() as session:
        session.execute(delete(OrderLeftoverRecord))
        session.execute(delete(OrderEventRecord))
        session.execute(delete(OrderItemRecord))
        session.execute(delete(OrderRecord))
        session.execute(delete(DraftRecord))
        session.execute(delete(ConversationRecord))
        session.execute(delete(ProcessedMessageRecord))
        session.commit()
    if norma_agent.get_agent.cache_info().currsize:
        checkpointer = getattr(norma_agent.get_agent().graph, "checkpointer", None)
        conn = getattr(checkpointer, "conn", None)
        if conn is not None:
            conn.close()
    norma_agent.get_agent.cache_clear()
    cp_path = Path(get_settings().checkpoint_db)
    bloqueado = False
    for suffix in ("", "-shm", "-wal"):
        p = Path(f"{cp_path}{suffix}")
        if p.exists():
            try:
                p.unlink()
            except OSError:
                bloqueado = True
    if bloqueado:
        _limpiar_checkpoints_sql(cp_path)


def _sembrar_conversaciones_demo(
    session, productos_activos: list[dict], ahora: datetime, customer_prefix: str = ""
) -> list[int]:
    """Crea 4 conversaciones realistas que cubren Pendientes, Resueltas, No resueltas e Historial."""
    p1, p2, p3 = productos_activos[0], productos_activos[1], productos_activos[2]

    # 1. Pendiente activa por condición comercial (hace 18 min) con carrito armado y audio silenciado
    conv_pendiente = ConversationRecord(
        customer_id=f"telegram:{customer_prefix}salon-aurora-01",
        channel="telegram",
        status="derivada",
        derivation_reason="condicion_comercial",
        created_at=ahora - timedelta(minutes=25),
        updated_at=ahora - timedelta(minutes=18),
    )
    # 2. Pendiente activa por consulta `a_consultar` (hace 9 min, bot sigue abierto)
    conv_consulta = ConversationRecord(
        customer_id=f"telegram:{customer_prefix}salon-brisa-02",
        channel="telegram",
        status="abierta",
        derivation_reason="a_consultar",
        created_at=ahora - timedelta(minutes=12),
        updated_at=ahora - timedelta(minutes=9),
    )
    # 3. Resuelta (descuento 10% aprobado y bot reactivado, conversación cerrada con orden)
    conv_resuelta = ConversationRecord(
        customer_id=f"telegram:{customer_prefix}salon-cielo-03",
        channel="telegram",
        status="cerrada",
        derivation_reason="condicion_comercial",
        resolution_type="descuento_volumen",
        discount_percentage=Decimal("10"),
        order_notes="Retiro mañana de 10 a 13 hs",
        operator_notes="Autorizado por compras por volumen mayorista",
        created_at=ahora - timedelta(hours=4),
        updated_at=ahora - timedelta(hours=3, minutes=20),
    )
    # 4. No resuelta (derivación vencida > 24 h sin atención)
    conv_vencida = ConversationRecord(
        customer_id=f"telegram:{customer_prefix}salon-duna-04",
        channel="telegram",
        status="derivada",
        derivation_reason="solicitud_humano",
        created_at=ahora - timedelta(hours=30),
        updated_at=ahora - timedelta(hours=29),
    )
    session.add_all([conv_pendiente, conv_consulta, conv_resuelta, conv_vencida])
    session.flush()

    # Carrito pendiente para la derivación activa (#1)
    cart_items = [
        {
            "sku": p1["sku"],
            "product_name": p1["nombre"],
            "presentation": p1["presentacion"],
            "brand": p1["marca"],
            "category": p1["categoria"],
            "quantity": 2,
            "unit_price": str(p1["precio"]),
        },
        {
            "sku": p2["sku"],
            "product_name": p2["nombre"],
            "presentation": p2["presentacion"],
            "brand": p2["marca"],
            "category": p2["categoria"],
            "quantity": 2,
            "unit_price": str(p2["precio"]),
        },
        {
            "sku": p3["sku"],
            "product_name": p3["nombre"],
            "presentation": p3["presentacion"],
            "brand": p3["marca"],
            "category": p3["categoria"],
            "quantity": 1,
            "unit_price": str(p3["precio"]),
        },
    ]
    cart_total = p1["precio"] * 2 + p2["precio"] * 2 + p3["precio"]
    session.add(
        DraftRecord(
            draft_id=f"DRF-DEMO-{conv_pendiente.id:03d}",
            version=1,
            conversation_id=conv_pendiente.id,
            customer_id=conv_pendiente.customer_id,
            channel="telegram",
            items=cart_items,
            total=cart_total,
            status=DraftStatus.PENDING_CONFIRMATION.value,
            created_at=ahora - timedelta(minutes=22),
            updated_at=ahora - timedelta(minutes=18),
        )
    )
    session.commit()

    # Poblar mensajes limpios en checkpoints.db (sin bloques internos function_call)
    agent = norma_agent.get_agent()
    historiales = {
        conv_pendiente.id: [
            HumanMessage(content=f"Hola! Quiero 2 {p1['nombre']}, 2 {p2['nombre']} y 1 {p3['nombre']}"),
            AIMessage(
                content=(
                    "¡Buenísimo! Te armé la propuesta con los 3 productos que pediste. "
                    f"Total estimado: ${cart_total:.2f}. ¿Lo confirmás así o sumás algo más?"
                )
            ),
            HumanMessage(content="Si llevo más cantidad me hacés un 10% de descuento? Pasame con ventas"),
            AIMessage(
                content=(
                    "Los descuentos especiales los tiene que autorizar el equipo de ventas. "
                    "Ya te paso con un asesor para que lo revise."
                )
            ),
            HumanMessage(
                content="[audio transcripto] Avísenme si me pueden sumar también un oxidante de 20 vol",
                additional_kwargs={"silenced": True},
            ),
        ],
        conv_consulta.id: [
            HumanMessage(content="Hola, tienen tintura Igora Royal tono 7.1?"),
            AIMessage(
                content=(
                    "La Igora Royal no la tengo cargada en el catálogo; te la consulto con el equipo. "
                    "¿Querés que mientras tanto te pase opciones de coloración de otras marcas?"
                )
            ),
            HumanMessage(content="No gracias, espero a que me confirmen esa"),
            AIMessage(content="Dale, quedamos así. Cuando quieras te tomo otro pedido por acá."),
        ],
        conv_resuelta.id: [
            HumanMessage(content="Necesito presupuesto con descuento por bulto de shampoo y máscara"),
            AIMessage(content="Te paso con alguien del equipo de ventas para revisar el descuento."),
            AIMessage(
                content=(
                    "[Operador] ¡Hola! Hablamos con el equipo de ventas y te autorizamos un 10% de descuento "
                    "en tu pedido. Si te parece bien, confirmame y te lo dejamos registrado."
                )
            ),
            HumanMessage(content="Dale perfecto, confirmalo así"),
            AIMessage(content="¡Listo! Pedido registrado con el 10% de descuento."),
        ],
        conv_vencida.id: [
            HumanMessage(content="Hola, necesito hablar con alguien por una factura del mes pasado"),
            AIMessage(content="Dale, te paso con alguien del equipo para que te atienda."),
        ],
    }
    for conv_id, msgs in historiales.items():
        agent.graph.update_state({"configurable": {"thread_id": str(conv_id)}}, {"messages": msgs})

    return [conv_pendiente.id, conv_consulta.id, conv_resuelta.id, conv_vencida.id]


def cargar_demo(
    ordenes: int = 600,
    semilla: int = 42,
    limpiar: bool = False,
    catalogo: Path = DEFAULT_CATALOG,
    prefijo_orden: str = "ORD-",
    customer_prefix: str = "",
    source_override: str | None = None,
) -> dict:
    """Siembra la base local con órdenes históricas desde 2024 y 4 conversaciones de ejemplo."""
    if get_settings().app_env == "production":
        raise RuntimeError("No se puede ejecutar cargar_demo_dashboard con APP_ENV=production.")

    init_db()
    if limpiar:
        _limpiar_base_y_checkpoints()

    productos = _leer_catalogo_csv(catalogo)
    if len(productos) < 10:
        raise ValueError(f"El catálogo {catalogo} tiene muy pocos productos ({len(productos)})")

    rng = random.Random(semilla)
    ahora = datetime.now(UTC)

    # Reservamos ~15 % de SKUs sin ventas para poblar la vista "Productos sin movimiento"
    productos_ordenados = list(productos)
    rng.shuffle(productos_ordenados)
    corte_activos = max(10, int(len(productos_ordenados) * 0.85))
    productos_activos = [p for p in productos_ordenados[:corte_activos] if p["stock"] > 0]
    if len(productos_activos) < 10:
        productos_activos = productos_ordenados[:corte_activos]

    # Pesos de popularidad (distribución Zipf suave para que haya productos "Top" claros)
    pesos_prod = [1.0 / ((i + 3) ** 0.75) for i in range(len(productos_activos))]
    fechas = _generar_fechas(ordenes, ahora, rng)
    conteo_estados: Counter[str] = Counter()
    facturacion_total = Decimal("0.00")

    with SessionLocal() as session:
        for idx, fecha in enumerate(fechas, start=1):
            canal = "telegram" if rng.random() < 0.82 else "web"
            customer_id, customer_name = rng.choice(SALONES_TELEGRAM if canal == "telegram" else SALONES_WEB)
            origen = rng.choices(["texto", "imagen", "audio"], weights=[62, 24, 14])[0]
            status, stock_applied = _estado_para_fecha(fecha, ahora, rng)
            conteo_estados[status] += 1

            # 1 a 5 renglones por pedido (sin repetir SKU dentro de la misma orden)
            n_items = rng.choices([1, 2, 3, 4, 5], weights=[18, 30, 26, 16, 10])[0]
            elegidos: list[dict] = []
            skus_vistos: set[str] = set()
            while len(elegidos) < n_items:
                prod = rng.choices(productos_activos, weights=pesos_prod, k=1)[0]
                if prod["sku"] not in skus_vistos:
                    skus_vistos.add(prod["sku"])
                    elegidos.append(prod)

            disc_pct = rng.choices([None, Decimal("5"), Decimal("10"), Decimal("15")], weights=[82, 8, 8, 2])[0]
            subtotal = Decimal("0.00")
            lineas: list[OrderItemRecord] = []
            for pos, prod in enumerate(elegidos, start=1):
                # Cantidades chicas en órdenes activas para no agotar el stock de pruebas en vivo
                max_qty = 2 if not stock_applied else min(6, max(1, prod["stock"] // 4))
                qty = rng.randint(1, max(1, max_qty))
                subtotal += prod["precio"] * qty
                lineas.append(
                    OrderItemRecord(
                        position=pos,
                        sku=prod["sku"],
                        product_name=prod["nombre"],
                        presentation=prod["presentacion"],
                        brand=prod["marca"],
                        category=prod["categoria"],
                        quantity=qty,
                        unit_price=prod["precio"],
                        match="exacta",
                    )
                )

            total = subtotal - descuento(subtotal, float(disc_pct) if disc_pct is not None else None)
            if status != OrderStatus.CANCELLED.value:
                facturacion_total += total

            order = OrderRecord(
                draft_id=f"DRF-{'DEMO' if prefijo_orden == DEMO_ORDER_PREFIX else 'SEED'}-{idx:04d}-{semilla}",
                customer_id=customer_id,
                customer_name=customer_name,
                channel=canal,
                source=source_override or origen,
                notes=rng.choice(NOTAS_EJEMPLO),
                status=status,
                sheets_synced=True,  # evita volcar órdenes demo al Google Sheet 2 real
                stock_applied=stock_applied,
                discount_percentage=disc_pct,
                total=total,
                created_at=fecha,
                lines=lineas,
                events=[
                    OrderEventRecord(
                        from_status=None,
                        to_status=OrderStatus.RECEIVED.value,
                        source="agente",
                        created_at=fecha,
                    )
                ],
            )
            if status != OrderStatus.RECEIVED.value:
                order.events.append(
                    OrderEventRecord(
                        from_status=OrderStatus.RECEIVED.value,
                        to_status=status,
                        source="operador",
                        created_at=fecha + timedelta(hours=rng.randint(1, 12)),
                    )
                )
            session.add(order)
            session.flush()
            order.order_id = (
                f"{DEMO_ORDER_PREFIX}{idx:04d}" if prefijo_orden == DEMO_ORDER_PREFIX else f"ORD-{order.id:04d}"
            )

        session.commit()
        conv_ids = _sembrar_conversaciones_demo(session, productos_activos, ahora, customer_prefix=customer_prefix)

    return {
        "ordenes": ordenes,
        "por_estado": dict(conteo_estados),
        "facturacion_total": facturacion_total,
        "conversaciones_demo": conv_ids,
    }


def estado_demo() -> dict[str, int | bool]:
    """Informa si el Modo Demo no destructivo está activo y cuántos registros demo existen (RF-182)."""
    init_db()
    with SessionLocal() as session:
        ordenes_demo = (
            session.scalar(
                select(func.count()).select_from(OrderRecord).where(OrderRecord.order_id.like(f"{DEMO_ORDER_PREFIX}%"))
            )
            or 0
        )
        convs_demo = (
            session.scalar(
                select(func.count())
                .select_from(ConversationRecord)
                .where(ConversationRecord.customer_id.in_(DEMO_CONV_CUSTOMER_IDS))
            )
            or 0
        )
    return {
        "dev_tools_enabled": get_settings().app_env == "development",
        "demo_active": ordenes_demo > 0 or convs_demo > 0,
        "demo_orders_count": int(ordenes_demo),
        "demo_conversations_count": int(convs_demo),
    }


def cargar_demo_no_destructivo(
    ordenes: int = 600,
    semilla: int = 42,
    catalogo: Path = DEFAULT_CATALOG,
) -> dict[str, int | bool]:
    """Activa el Modo Demo insertando `DEMO-*` y conversaciones demo sin tocar registros reales (RF-182)."""
    if get_settings().app_env != "development":
        raise RuntimeError("El Modo Demo solo está habilitado con APP_ENV=development.")
    actual = estado_demo()
    if actual["demo_active"]:
        return actual
    cargar_demo(
        ordenes=ordenes,
        semilla=semilla,
        limpiar=False,
        catalogo=catalogo,
        prefijo_orden=DEMO_ORDER_PREFIX,
        customer_prefix="demo-",
        source_override="demo",
    )
    return estado_demo()


def eliminar_demo() -> dict[str, int | bool]:
    """Desactiva el Modo Demo borrando únicamente registros `DEMO-*` y conversaciones demo (RF-182)."""
    if get_settings().app_env != "development":
        raise RuntimeError("El Modo Demo solo está habilitado con APP_ENV=development.")
    init_db()
    with SessionLocal() as session:
        demo_order_ids = list(
            session.scalars(select(OrderRecord.id).where(OrderRecord.order_id.like(f"{DEMO_ORDER_PREFIX}%"))).all()
        )
        if demo_order_ids:
            session.execute(delete(OrderLeftoverRecord).where(OrderLeftoverRecord.order_pk.in_(demo_order_ids)))
            session.execute(delete(OrderEventRecord).where(OrderEventRecord.order_pk.in_(demo_order_ids)))
            session.execute(delete(OrderItemRecord).where(OrderItemRecord.order_pk.in_(demo_order_ids)))
            session.execute(delete(OrderRecord).where(OrderRecord.id.in_(demo_order_ids)))

        demo_conv_ids = list(
            session.scalars(
                select(ConversationRecord.id).where(ConversationRecord.customer_id.in_(DEMO_CONV_CUSTOMER_IDS))
            ).all()
        )
        if demo_conv_ids:
            session.execute(delete(DraftRecord).where(DraftRecord.conversation_id.in_(demo_conv_ids)))
            session.execute(delete(ConversationRecord).where(ConversationRecord.id.in_(demo_conv_ids)))
        session.execute(delete(DraftRecord).where(DraftRecord.customer_id.in_(DEMO_CONV_CUSTOMER_IDS)))
        session.commit()
    return estado_demo()


def limpiar_todo_local() -> dict[str, int]:
    """Vacía todas las tablas locales de SQLite y `checkpoints.db` en `APP_ENV=development` (RF-183)."""
    if get_settings().app_env != "development":
        raise RuntimeError("El reset de pruebas solo está habilitado con APP_ENV=development.")
    init_db()
    with SessionLocal() as session:
        ordenes = session.scalar(select(func.count()).select_from(OrderRecord)) or 0
        borradores = session.scalar(select(func.count()).select_from(DraftRecord)) or 0
        conversaciones = session.scalar(select(func.count()).select_from(ConversationRecord)) or 0
    _limpiar_base_y_checkpoints()
    return {
        "orders_deleted": int(ordenes),
        "drafts_deleted": int(borradores),
        "conversations_deleted": int(conversaciones),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Carga datos demo realistas en data/norma.db y data/checkpoints.db.")
    parser.add_argument("--ordenes", type=int, default=600, help="Cantidad de órdenes sintéticas (default: 600)")
    parser.add_argument("--semilla", type=int, default=42, help="Semilla aleatoria para reproducibilidad (default: 42)")
    parser.add_argument("--limpiar", action="store_true", help="Vacía tablas locales y checkpoints antes de cargar")
    parser.add_argument(
        "--si",
        action="store_true",
        help="Confirma el borrado con --limpiar sin pedir confirmación interactiva",
    )
    args = parser.parse_args(argv)

    if args.limpiar and not args.si:
        settings = get_settings()
        print(f"⚠️  Se van a borrar todas las órdenes, borradores, conversaciones de {settings.database_url}")
        print(f"    y los checkpoints de {settings.checkpoint_db}.")
        respuesta = input("¿Confirmás vaciar la base local antes de cargar la demo? [s/N]: ").strip().lower()
        if respuesta not in {"s", "si", "sí", "y", "yes"}:
            print("Operación cancelada. No se modificó la base.")
            return 1

    resumen = cargar_demo(ordenes=args.ordenes, semilla=args.semilla, limpiar=args.limpiar)
    print(f"✅ Base demo cargada: {resumen['ordenes']} órdenes (2024 → hoy), sheets_synced=True")
    print(f"   Por estado: {resumen['por_estado']}")
    print(f"   Facturación no cancelada: ${resumen['facturacion_total']:,.2f}")
    print(f"   Conversaciones demo creadas: {resumen['conversaciones_demo']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
