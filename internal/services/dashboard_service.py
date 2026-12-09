"""Servicio del dashboard operativo: métricas, pedidos, stock y derivaciones (RF-22 a RF-25, RF-80 a RF-83)."""

import logging
from collections import defaultdict
from copy import deepcopy
from datetime import UTC, date, datetime, timedelta
from decimal import Decimal
from typing import Any, Literal
from uuid import uuid4
from zoneinfo import ZoneInfo

from fastapi import HTTPException
from langchain_core.messages import AIMessage, HumanMessage
from sqlalchemy import and_, or_, select, update

from internal.agent.norma_agent import get_agent
from internal.config import get_settings
from internal.database.connection import SessionLocal
from internal.database.models import ConversationRecord, DraftRecord, OrderRecord
from internal.schemas.dashboard_schema import (
    BreakdownItem,
    ConversationDetailResponse,
    ConversationMessageItem,
    ConversationResolveRequest,
    DashboardConversationItem,
    DashboardDraftLineItem,
    DashboardMetrics,
    DashboardOrderItem,
    DashboardOrderLineItem,
    DashboardPendingDraft,
    DashboardStockItem,
    DashboardSummary,
    DraftItemInput,
    TimeSeriesPoint,
    TopProductItem,
)
from internal.schemas.order_schema import (
    Channel,
    DraftStatus,
    OrderDraft,
    OrderItem,
    OrderStatus,
    descuento,
    items_total,
)
from internal.services import inventory_service, sheets_service, telegram_service, validation_service

logger = logging.getLogger(__name__)

AR_TZ = ZoneInfo("America/Argentina/Buenos_Aires")
MESES_ES = ("", "Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic")


def get_summary(period: Literal["all", "today", "yesterday", "7d", "30d"] = "all") -> DashboardSummary:
    """Calcula los indicadores principales para el dashboard (RF-22, CA-25)."""
    now_ar = datetime.now(AR_TZ)
    today_date = now_ar.date()

    orders = _get_all_orders()

    orders_by_status: dict[str, int] = {
        OrderStatus.RECEIVED.value: 0,
        OrderStatus.PREPARED.value: 0,
        OrderStatus.PICKED_UP.value: 0,
        OrderStatus.DISPATCHED.value: 0,
        OrderStatus.DELIVERED.value: 0,
        OrderStatus.CANCELLED.value: 0,
    }

    orders_count = 0
    distinct_skus: set[str] = set()

    for o in orders:
        if not _in_period(o["created_at"], period, today_date):
            continue

        st = o["status"]
        if st in orders_by_status:
            orders_by_status[st] += 1
        else:
            orders_by_status[st] = 1

        orders_count += 1
        for it in o.get("items", []):
            sku = it.get("sku")
            if sku:
                distinct_skus.add(sku)

    # Catálogo y stock bajo
    catalog = inventory_service.get_catalog()
    low_stock_products = [p for p in catalog if p.is_low_stock]
    low_stock_skus = [p.sku for p in low_stock_products]

    # Derivaciones pendientes vs. vencidas (> conversation_timeout_hours) + consultas `a_consultar` sin atender (RF-173)
    now_utc = datetime.now(UTC)
    pending_derivations_count = 0
    expired_derivations_count = 0
    with SessionLocal() as session:
        pendientes = session.scalars(
            select(ConversationRecord).where(
                or_(
                    ConversationRecord.status == "derivada",
                    and_(
                        ConversationRecord.status == "abierta",
                        ConversationRecord.derivation_reason == "a_consultar",
                        ConversationRecord.resolution_type.is_(None),
                    ),
                )
            )
        ).all()
        for conv in pendientes:
            _, expired = _derivation_sla(conv, now_utc)
            if expired:
                expired_derivations_count += 1
            else:
                pending_derivations_count += 1

    return DashboardSummary(
        orders_today=orders_count,
        orders_by_status=orders_by_status,
        distinct_products_today=len(distinct_skus),
        low_stock_products_count=len(low_stock_products),
        low_stock_skus=low_stock_skus,
        pending_derivations_count=pending_derivations_count,
        expired_derivations_count=expired_derivations_count,
        period=period,
    )


def get_orders(status: str | None = None, limit: int = 50, offset: int = 0) -> list[DashboardOrderItem]:
    """Lista pedidos para la vista de gestión operativa (RF-23)."""
    all_orders = _get_all_orders()
    if status:
        all_orders = [o for o in all_orders if o["status"].lower() == status.lower()]
    catalog_prices = _catalog_prices() if all_orders else {}

    # Ordenar por fecha descendente
    all_orders.sort(key=lambda o: o["created_at"], reverse=True)
    page = all_orders[offset : offset + limit]

    result: list[DashboardOrderItem] = []
    for o in page:
        items = o.get("items", [])
        line_items: list[DashboardOrderLineItem] = []
        subtotal = Decimal(0)
        for it in items:
            qty = int(it.get("quantity", 0))
            unit_price = _line_price(it, catalog_prices)
            item_subtotal = unit_price * qty
            subtotal += item_subtotal
            line_items.append(
                DashboardOrderLineItem(
                    sku=str(it.get("sku", "")),
                    product_name=str(it.get("product_name", "")),
                    presentation=it.get("presentation"),
                    quantity=qty,
                    unit_price=unit_price,
                    subtotal=item_subtotal,
                )
            )
        discount_percentage = o.get("discount_percentage")
        total = subtotal - descuento(subtotal, discount_percentage)

        items_summary = "; ".join(f"{it.quantity} x {it.product_name} ({it.sku})" for it in line_items)
        result.append(
            DashboardOrderItem(
                order_id=o["order_id"],
                created_at=o["created_at"],
                customer_id=o["customer_id"],
                channel=o["channel"],
                status=o["status"],
                notes=o.get("notes"),
                items_summary=items_summary,
                items=line_items,
                subtotal=subtotal,
                discount_percentage=discount_percentage,
                total=total,
                stock_applied=o.get("stock_applied", False),
                read_only=o.get("read_only", False),
            )
        )
    return result


def _period_bucket(dt: datetime, granularity: Literal["day", "week", "month", "year"]) -> tuple[str, str]:
    """Devuelve (period_key ordenable, period_label legible) en zona horaria Argentina."""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    dt_ar = dt.astimezone(AR_TZ)
    if granularity == "week":
        iso_year, iso_week, _ = dt_ar.isocalendar()
        monday = dt_ar.date() - timedelta(days=dt_ar.weekday())
        return f"{iso_year}-W{iso_week:02d}", f"Sem {monday.strftime('%d/%m/%y')}"
    if granularity == "month":
        return dt_ar.strftime("%Y-%m"), f"{MESES_ES[dt_ar.month]} {dt_ar.year}"
    if granularity == "year":
        y = dt_ar.strftime("%Y")
        return y, y
    return dt_ar.strftime("%Y-%m-%d"), dt_ar.strftime("%d/%m/%Y")


def _catalog_prices() -> dict[str, Decimal]:
    return {p.sku: p.price for p in inventory_service.get_catalog()}


def _line_price(item: dict[str, Any], catalog_prices: dict[str, Decimal]) -> Decimal:
    """Precio unitario de una línea: el que quedó en el pedido o, si no tiene, el del catálogo (RF-82, RF-83, CA-140).

    Es el único criterio: Pedidos y Ventas & KPIs muestran el mismo total para el mismo pedido.
    """
    raw_price = item.get("unit_price")
    if raw_price is not None:
        return Decimal(str(raw_price))
    return catalog_prices.get(str(item.get("sku", "")), Decimal(0))


def _order_revenue(order: dict[str, Any], catalog_prices: dict[str, Decimal]) -> Decimal:
    """Total de la orden con `_line_price` y descuento si corresponde (RF-82, CA-140)."""
    lineas = (_line_price(it, catalog_prices) * int(it.get("quantity", 0)) for it in order.get("items", []))
    subtotal = sum(lineas, Decimal(0))
    return subtotal - descuento(subtotal, order.get("discount_percentage"))


def _in_period(
    dt: datetime,
    period: Literal["all", "today", "yesterday", "7d", "30d", "custom"],
    today_ar: date,
    date_from: date | None = None,
    date_to: date | None = None,
) -> bool:
    if period == "all":
        return True
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    order_date = dt.astimezone(AR_TZ).date()
    if period == "custom":
        if date_from and order_date < date_from:
            return False
        if date_to and order_date > date_to:
            return False
        return True
    if period == "today":
        return order_date == today_ar
    if period == "yesterday":
        return order_date == (today_ar - timedelta(days=1))
    days = 7 if period == "7d" else 30
    return order_date >= (today_ar - timedelta(days=days - 1))


def get_metrics(
    granularity: Literal["day", "week", "month", "year"] = "day",
    breakdown_by: Literal["category", "brand"] = "category",
    period: Literal["all", "today", "yesterday", "7d", "30d", "custom"] = "all",
    date_from: date | None = None,
    date_to: date | None = None,
    channel: str | None = None,
) -> DashboardMetrics:
    """Calcula KPIs económicos, evolución temporal de ventas y desglose por categoría/marca."""
    if date_from and date_to and date_from > date_to:
        raise HTTPException(status_code=400, detail="La fecha inicial no puede ser mayor que la fecha final")

    catalog = inventory_service.get_catalog()
    catalog_by_sku = {p.sku: p for p in catalog}
    catalog_prices = {p.sku: p.price for p in catalog}
    catalog_valuation = sum((p.price * p.stock for p in catalog), Decimal(0))
    total_catalog_count = len(catalog)
    healthy_stock_count = sum(1 for p in catalog if not p.is_low_stock)
    stock_health_pct = round((healthy_stock_count / total_catalog_count) * 100, 1) if total_catalog_count else 100.0

    today_ar = datetime.now(AR_TZ).date()
    raw_orders = _get_all_orders()
    effective_period = "custom" if (period == "custom" or date_from is not None or date_to is not None) else period
    all_orders = [
        o
        for o in raw_orders
        if _in_period(o["created_at"], effective_period, today_ar, date_from=date_from, date_to=date_to)
        and (not channel or o["channel"].lower() == channel.lower())
    ]

    cancelled_orders = [o for o in all_orders if o["status"] == OrderStatus.CANCELLED.value]
    active_orders = [o for o in all_orders if o["status"] != OrderStatus.CANCELLED.value]

    completed_statuses = {OrderStatus.PICKED_UP.value, OrderStatus.DELIVERED.value}
    total_revenue = Decimal(0)
    completed_revenue = Decimal(0)
    in_progress_revenue = Decimal(0)
    completed_orders_count = 0
    in_progress_orders_count = 0
    cancelled_revenue = sum((_order_revenue(o, catalog_prices) for o in cancelled_orders), Decimal(0))

    series_map: dict[str, dict[str, Any]] = {}
    breakdown_map: dict[str, dict[str, Any]] = defaultdict(lambda: {"revenue": Decimal(0), "units": 0, "orders": set()})
    channel_map: dict[str, dict[str, Any]] = defaultdict(lambda: {"revenue": Decimal(0), "units": 0, "orders": 0})
    products_map: dict[str, dict[str, Any]] = {}

    for o in active_orders:
        rev = _order_revenue(o, catalog_prices)
        total_revenue += rev
        if o["status"] in completed_statuses:
            completed_revenue += rev
            completed_orders_count += 1
        else:
            in_progress_revenue += rev
            in_progress_orders_count += 1

        order_units = sum(int(it.get("quantity", 0)) for it in o.get("items", []))
        ch_name = (o.get("channel") or "web").capitalize()
        channel_map[ch_name]["revenue"] += rev
        channel_map[ch_name]["orders"] += 1
        channel_map[ch_name]["units"] += order_units

        pkey, plabel = _period_bucket(o["created_at"], granularity)
        if pkey not in series_map:
            series_map[pkey] = {"label": plabel, "revenue": Decimal(0), "orders_count": 0, "units_count": 0}
        series_map[pkey]["revenue"] += rev
        series_map[pkey]["orders_count"] += 1
        series_map[pkey]["units_count"] += order_units

        for it in o.get("items", []):
            sku = str(it.get("sku", ""))
            qty = int(it.get("quantity", 0))
            line_rev = _line_price(it, catalog_prices) * qty

            prod = catalog_by_sku.get(sku)
            brand = (prod.brand if prod and prod.brand else None) or "Sin marca"
            category = (prod.category if prod and prod.category else None) or "Sin categoría"
            group_key = brand if breakdown_by == "brand" else category

            breakdown_map[group_key]["revenue"] += line_rev
            breakdown_map[group_key]["units"] += qty
            breakdown_map[group_key]["orders"].add(o["order_id"])

            if sku not in products_map:
                products_map[sku] = {
                    "name": prod.name if prod else str(it.get("product_name", sku)),
                    "brand": brand,
                    "category": category,
                    "units": 0,
                    "revenue": Decimal(0),
                }
            products_map[sku]["units"] += qty
            products_map[sku]["revenue"] += line_rev

    total_orders_count = len(all_orders)
    active_count = len(active_orders)
    cancelled_count = len(cancelled_orders)
    average_ticket = (total_revenue / active_count).quantize(Decimal("0.01")) if active_count else Decimal("0.00")
    cancellation_rate = round((cancelled_count / total_orders_count) * 100, 1) if total_orders_count else 0.0
    completion_rate = round((completed_orders_count / total_orders_count) * 100, 1) if total_orders_count else 0.0

    time_series = [
        TimeSeriesPoint(
            period_key=k,
            period_label=v["label"],
            revenue=v["revenue"],
            orders_count=v["orders_count"],
            units_count=v["units_count"],
        )
        for k, v in sorted(series_map.items(), key=lambda pair: pair[0])
    ]

    breakdown = [
        BreakdownItem(
            name=name,
            revenue=vals["revenue"],
            units=vals["units"],
            orders_count=len(vals["orders"]),
            percentage=round(float(vals["revenue"] / total_revenue * 100), 1) if total_revenue > 0 else 0.0,
        )
        for name, vals in sorted(breakdown_map.items(), key=lambda pair: pair[1]["revenue"], reverse=True)
    ]

    gross_plus_cancelled = total_revenue + cancelled_revenue
    status_breakdown = [
        BreakdownItem(
            name="Concretado",
            revenue=completed_revenue,
            units=completed_orders_count,
            orders_count=completed_orders_count,
            percentage=round(float(completed_revenue / gross_plus_cancelled * 100), 1)
            if gross_plus_cancelled > 0
            else 0.0,
        ),
        BreakdownItem(
            name="En curso",
            revenue=in_progress_revenue,
            units=in_progress_orders_count,
            orders_count=in_progress_orders_count,
            percentage=round(float(in_progress_revenue / gross_plus_cancelled * 100), 1)
            if gross_plus_cancelled > 0
            else 0.0,
        ),
        BreakdownItem(
            name="Cancelado",
            revenue=cancelled_revenue,
            units=cancelled_count,
            orders_count=cancelled_count,
            percentage=round(float(cancelled_revenue / gross_plus_cancelled * 100), 1)
            if gross_plus_cancelled > 0
            else 0.0,
        ),
    ]

    channel_breakdown = [
        BreakdownItem(
            name=name,
            revenue=vals["revenue"],
            units=vals["units"],
            orders_count=vals["orders"],
            percentage=round(float(vals["revenue"] / total_revenue * 100), 1) if total_revenue > 0 else 0.0,
        )
        for name, vals in sorted(channel_map.items(), key=lambda pair: pair[1]["revenue"], reverse=True)
    ]

    top_products = [
        TopProductItem(
            sku=sku,
            name=vals["name"],
            brand=vals["brand"],
            category=vals["category"],
            units=vals["units"],
            revenue=vals["revenue"],
        )
        for sku, vals in sorted(products_map.items(), key=lambda pair: pair[1]["revenue"], reverse=True)[:10]
    ]

    sold_skus = set(products_map.keys())
    no_movement_candidates = [p for p in catalog if p.sku not in sold_skus and p.stock > 0]
    no_movement_candidates.sort(key=lambda p: p.price * p.stock, reverse=True)
    no_movement_products = [
        DashboardStockItem(
            sku=p.sku,
            name=p.name,
            brand=p.brand,
            presentation=p.presentation,
            category=p.category,
            price=p.price,
            stock=p.stock,
            min_stock=p.min_stock,
            is_low_stock=p.is_low_stock,
        )
        for p in no_movement_candidates[:10]
    ]

    return DashboardMetrics(
        total_revenue=total_revenue,
        completed_revenue=completed_revenue,
        in_progress_revenue=in_progress_revenue,
        cancelled_revenue=cancelled_revenue,
        average_ticket=average_ticket,
        active_orders_count=active_count,
        completed_orders_count=completed_orders_count,
        in_progress_orders_count=in_progress_orders_count,
        cancelled_orders_count=cancelled_count,
        cancellation_rate=cancellation_rate,
        completion_rate=completion_rate,
        catalog_valuation=catalog_valuation,
        stock_health_pct=stock_health_pct,
        healthy_stock_count=healthy_stock_count,
        total_catalog_count=total_catalog_count,
        granularity=granularity,
        breakdown_by=breakdown_by,
        period=effective_period,
        date_from=date_from,
        date_to=date_to,
        channel=channel,
        time_series=time_series,
        breakdown=breakdown,
        status_breakdown=status_breakdown,
        channel_breakdown=channel_breakdown,
        top_products=top_products,
        no_movement_products=no_movement_products,
    )


def get_stock(low_only: bool = False) -> list[DashboardStockItem]:
    """Lista productos del catálogo con su stock disponible neto y alerta de stock bajo (RF-23)."""
    catalog = inventory_service.get_catalog()
    if low_only:
        catalog = [p for p in catalog if p.is_low_stock]

    return [
        DashboardStockItem(
            sku=p.sku,
            name=p.name,
            brand=p.brand,
            presentation=p.presentation,
            category=p.category,
            price=p.price,
            stock=p.stock,
            min_stock=p.min_stock,
            is_low_stock=p.is_low_stock,
        )
        for p in catalog
    ]


def _derivation_sla(conv: ConversationRecord, now: datetime | None = None) -> tuple[int | None, bool]:
    """Calcula (waiting_minutes, is_expired) para una conversación derivada contra `conversation_timeout_hours`."""
    if conv.status != "derivada":
        return None, False
    momento = now or datetime.now(UTC)
    elapsed_seconds = max(0.0, (momento - _con_zona(conv.updated_at)).total_seconds())
    timeout_seconds = get_settings().conversation_timeout_hours * 3600
    return int(elapsed_seconds // 60), elapsed_seconds > timeout_seconds


def _count_silenced_messages(conversation_id: int, raw_messages: list[Any] | None = None) -> int:
    """Cuenta mensajes del cliente marcados como `silenced` posteriores al último mensaje del operador."""
    if raw_messages is None:
        try:
            agent = get_agent()
            config = {"configurable": {"thread_id": str(conversation_id)}}
            state = agent.graph.get_state(config)
            raw_messages = state.values.get("messages", []) if state else []
        except Exception:
            return 0
    count = 0
    for m in raw_messages:
        if isinstance(m, AIMessage) and str(m.content).startswith("[Operador]"):
            count = 0
        elif isinstance(m, HumanMessage) and m.additional_kwargs.get("silenced"):
            count += 1
    return count


def _build_pending_draft(
    session: Any, conversation_id: int, discount_percentage: Decimal | float | None
) -> DashboardPendingDraft | None:
    """Arma el detalle del borrador pendiente con stock disponible neto actual (RF-174)."""
    draft_rec = session.scalar(
        select(DraftRecord)
        .where(
            DraftRecord.conversation_id == conversation_id,
            DraftRecord.status == DraftStatus.PENDING_CONFIRMATION.value,
        )
        .order_by(DraftRecord.version.desc())
        .limit(1)
    )
    if not draft_rec:
        return None
    catalog_by_sku = {p.sku: p for p in inventory_service.get_catalog()}
    line_items: list[DashboardDraftLineItem] = []
    subtotal = Decimal(0)
    for raw in draft_rec.items or []:
        sku = str(raw.get("sku", ""))
        qty = int(raw.get("quantity", 0))
        prod = catalog_by_sku.get(sku)
        raw_price = raw.get("unit_price")
        unit_price = Decimal(str(raw_price)) if raw_price is not None else (prod.price if prod else Decimal(0))
        line_sub = unit_price * qty
        subtotal += line_sub
        line_items.append(
            DashboardDraftLineItem(
                sku=sku,
                product_name=str(raw.get("product_name") or (prod.name if prod else sku)),
                presentation=raw.get("presentation") or (prod.presentation if prod else None),
                quantity=qty,
                unit_price=unit_price,
                subtotal=line_sub,
                available_stock=prod.stock if prod else None,
                note=raw.get("note"),
            )
        )
    disc_float = float(discount_percentage) if discount_percentage is not None else None
    total = subtotal - descuento(subtotal, disc_float)
    return DashboardPendingDraft(
        draft_id=draft_rec.draft_id,
        version=draft_rec.version,
        items=line_items,
        subtotal=subtotal,
        discount_percentage=disc_float,
        total=total,
        notes=draft_rec.notes,
    )


def _validate_operator_items(raw_items: list[DraftItemInput]) -> list[OrderItem]:
    """Valida SKUs y stock disponible neto contra el catálogo real; precios siempre desde el catálogo (RF-174)."""
    catalog_by_sku = {p.sku: p for p in inventory_service.get_catalog()}
    qty_by_sku: dict[str, int] = defaultdict(int)
    for it in raw_items:
        if it.sku not in catalog_by_sku:
            raise HTTPException(status_code=422, detail=f"SKU inexistente en catálogo: {it.sku}")
        qty_by_sku[it.sku] += it.quantity
    for sku, total_qty in qty_by_sku.items():
        prod = catalog_by_sku[sku]
        if total_qty > prod.stock:
            raise HTTPException(
                status_code=422,
                detail=f"Stock insuficiente para {prod.name} ({sku}): pedido {total_qty}, disponible {prod.stock}.",
            )
    validated: list[OrderItem] = []
    for it in raw_items:
        prod = catalog_by_sku[it.sku]
        validated.append(
            OrderItem(
                sku=prod.sku,
                product_name=prod.name,
                presentation=prod.presentation,
                brand=prod.brand,
                category=prod.category,
                quantity=it.quantity,
                unit_price=prod.price,
                note=it.note.strip() if it.note and it.note.strip() else None,
            )
        )
    return validated


def get_conversations(state: str | None = None) -> list[DashboardConversationItem]:
    """Lista conversaciones con filtro opcional ('derivada', 'resuelta', 'abierta' o 'todas') (RF-24, RF-173)."""
    now_utc = datetime.now(UTC)
    with SessionLocal() as session:
        query = select(ConversationRecord)
        if state in ("todas", "historial"):
            query = query.where(
                or_(
                    ConversationRecord.status == "derivada",
                    ConversationRecord.derivation_reason.is_not(None),
                    ConversationRecord.resolution_type.is_not(None),
                )
            )
        elif state == "a_consultar":
            query = query.where(ConversationRecord.derivation_reason == "a_consultar")
        elif state == "atendidas":
            query = query.where(
                and_(
                    ConversationRecord.resolution_type.is_not(None),
                    ConversationRecord.resolution_type != "sin_resolver",
                    ConversationRecord.status != "derivada",
                )
            )
        elif state in ("derivada", "no_resueltas"):
            query = query.where(
                or_(
                    ConversationRecord.status == "derivada",
                    and_(
                        ConversationRecord.status == "abierta",
                        ConversationRecord.derivation_reason == "a_consultar",
                        ConversationRecord.resolution_type.is_(None),
                    ),
                    ConversationRecord.resolution_type == "sin_resolver",
                )
            )
        elif state:
            query = query.where(ConversationRecord.status == state)
        query = query.order_by(ConversationRecord.updated_at.desc())
        records = session.scalars(query).all()
        items: list[DashboardConversationItem] = []
        for r in records:
            waiting_minutes, is_expired = _derivation_sla(r, now_utc)
            if state == "derivada" and (is_expired or r.resolution_type == "sin_resolver"):
                continue
            if state == "no_resueltas" and not (is_expired or r.resolution_type == "sin_resolver"):
                continue
            silenced_count = _count_silenced_messages(r.id) if r.status == "derivada" else 0
            items.append(
                DashboardConversationItem(
                    id=r.id,
                    customer_id=r.customer_id,
                    channel=r.channel,
                    status=r.status,
                    derivation_reason=r.derivation_reason,
                    discount_percentage=r.discount_percentage,
                    operator_notes=r.operator_notes,
                    order_notes=r.order_notes,
                    resolution_type=r.resolution_type,
                    waiting_minutes=waiting_minutes,
                    is_expired=is_expired,
                    silenced_messages_count=silenced_count,
                    created_at=r.created_at,
                    updated_at=r.updated_at,
                )
            )
        return items


def _extract_visible_ai_text(message: AIMessage) -> str:
    """Extrae solo el texto visible para humanos de un AIMessage (ignora bloques internos function_call/reasoning)."""
    raw = message.content
    if isinstance(raw, str):
        return raw.strip()
    if isinstance(raw, list):
        parts: list[str] = []
        for block in raw:
            if isinstance(block, str) and block.strip():
                parts.append(block.strip())
            elif isinstance(block, dict) and block.get("type") in ("text", "output_text"):
                txt = str(block.get("text") or "").strip()
                if txt:
                    parts.append(txt)
        return "\n".join(parts).strip()
    return ""


def get_conversation_detail(conversation_id: int) -> ConversationDetailResponse:
    """Detalle de una conversación con el historial de mensajes, SLA y propuesta vigente (RF-24, RF-173, RF-174)."""
    now_utc = datetime.now(UTC)
    with SessionLocal() as session:
        conv = session.get(ConversationRecord, conversation_id)
        if not conv:
            raise HTTPException(status_code=404, detail="Conversación no encontrada")

        raw_messages: list[Any] = []
        messages: list[ConversationMessageItem] = []
        try:
            agent = get_agent()
            config = {"configurable": {"thread_id": str(conversation_id)}}
            state = agent.graph.get_state(config)
            raw_messages = state.values.get("messages", []) if state else []
            for m in raw_messages:
                if isinstance(m, HumanMessage):
                    content = str(m.content).strip()
                    if content:
                        messages.append(ConversationMessageItem(role="cliente", content=content))
                elif isinstance(m, AIMessage):
                    content = _extract_visible_ai_text(m)
                    if content.startswith("[Operador]"):
                        messages.append(
                            ConversationMessageItem(role="operador", content=content.removeprefix("[Operador]").strip())
                        )
                    elif content:
                        messages.append(ConversationMessageItem(role="norma", content=content))
        except Exception as exc:
            logger.warning(
                "No se pudieron cargar los mensajes del grafo para conversation_id=%s: %s", conversation_id, exc
            )

        waiting_minutes, is_expired = _derivation_sla(conv, now_utc)
        silenced_count = _count_silenced_messages(conv.id, raw_messages) if conv.status == "derivada" else 0
        pending_draft = _build_pending_draft(session, conv.id, conv.discount_percentage)

        return ConversationDetailResponse(
            id=conv.id,
            customer_id=conv.customer_id,
            channel=conv.channel,
            status=conv.status,
            derivation_reason=conv.derivation_reason,
            discount_percentage=conv.discount_percentage,
            operator_notes=conv.operator_notes,
            order_notes=conv.order_notes,
            resolution_type=conv.resolution_type,
            waiting_minutes=waiting_minutes,
            is_expired=is_expired,
            silenced_messages_count=silenced_count,
            pending_draft=pending_draft,
            created_at=conv.created_at,
            updated_at=conv.updated_at,
            messages=messages,
        )


def _notas_con_acuerdo(notas: str | None, acuerdo: str | None) -> str | None:
    """Las notas del pedido con el acuerdo vigente: lo agrega o reemplaza y, si ya no hay acuerdo, lo saca."""
    if acuerdo:
        try:
            return validation_service.merge_order_notes(notas, acuerdo)
        except validation_service.OrderNotesTooLongError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
    return validation_service.quitar_acuerdo(notas)


def resolve_conversation(
    conversation_id: int, request: ConversationResolveRequest
) -> ConversationDetailResponse:
    """Resuelve una derivación humana: actualiza condición/carrito, envía mensaje y reactiva o no al bot."""
    msg_text = request.message.strip() if request.message and request.message.strip() else None
    fields = request.model_fields_set
    has_discount = "discount_percentage" in fields
    has_operator_notes = "operator_notes" in fields
    has_order_notes = "order_notes" in fields
    has_items = "items" in fields and request.items is not None
    clean_order_notes = request.order_notes.strip() if request.order_notes and request.order_notes.strip() else None
    if has_order_notes and clean_order_notes:
        _notas_con_acuerdo(None, clean_order_notes)
    validated_items: list[OrderItem] | None = None
    if has_items:
        validated_items = _validate_operator_items(request.items or [])

    with SessionLocal() as session:
        conv = session.get(ConversationRecord, conversation_id)
        if not conv:
            raise HTTPException(status_code=404, detail="Conversación no encontrada")
        es_consulta_atendible = conv.status == "abierta" and conv.derivation_reason == "a_consultar"
        if conv.status != "derivada" and not es_consulta_atendible:
            raise HTTPException(
                status_code=409,
                detail=(
                    f"Solo se pueden resolver conversaciones en estado 'derivada' (estado actual: '{conv.status}')."
                ),
            )

        # 1. Validar soporte de canal antes de mutar la base o enviar
        chat_id: int | None = None
        if msg_text:
            if conv.channel == "telegram" and conv.customer_id.startswith("telegram:"):
                chat_id = int(conv.customer_id.split(":")[1])
            else:
                raise HTTPException(
                    status_code=501,
                    detail=(
                        f"El canal '{conv.channel}' todavía no soporta envío directo de mensajes desde el dashboard."
                    ),
                )

        # 2. Preparar actualización en base de datos y validar con flush antes de enviar a Telegram
        # `operator_notes` es estrictamente interno; `order_notes` son los acuerdos operativos del pedido.
        conv.resolution_type = request.resolution_type
        if has_operator_notes:
            conv.operator_notes = request.operator_notes
        if has_order_notes:
            conv.order_notes = clean_order_notes
        if has_discount:
            conv.discount_percentage = (
                Decimal(str(request.discount_percentage)) if request.discount_percentage is not None else None
            )
        conv.updated_at = datetime.now(UTC)
        if request.reactivate_bot:
            # Si pasaron las 24 h de silencio y el cliente abrió otra conversación abierta más nueva,
            # la vencemos y descartamos sus borradores para que la conversación reactivada sea la única activa.
            otras_abiertas = session.scalars(
                select(ConversationRecord).where(
                    ConversationRecord.customer_id == conv.customer_id,
                    ConversationRecord.channel == conv.channel,
                    ConversationRecord.status == "abierta",
                    ConversationRecord.id != conv.id,
                )
            ).all()
            for otra in otras_abiertas:
                otra.status = "vencida"
                otra.updated_at = datetime.now(UTC)
                session.execute(
                    update(DraftRecord)
                    .where(
                        DraftRecord.conversation_id == otra.id,
                        DraftRecord.status == DraftStatus.PENDING_CONFIRMATION.value,
                    )
                    .values(status=DraftStatus.DISCARDED.value)
                )
            conv.status = "abierta"
        elif request.close_conversation:
            conv.status = "resuelta"

        # Actualizar o crear/descartar propuesta pendiente en la base (RF-174)
        condiciones_cambiaron = has_discount or has_order_notes or has_items
        updated_order_draft: OrderDraft | None = None
        draft_discarded = False
        pending_draft = session.scalar(
            select(DraftRecord)
            .where(
                DraftRecord.conversation_id == conversation_id,
                DraftRecord.status == DraftStatus.PENDING_CONFIRMATION.value,
            )
            .order_by(DraftRecord.version.desc())
            .limit(1)
        )
        effective_discount = float(conv.discount_percentage) if conv.discount_percentage is not None else None

        if has_items and validated_items is not None:
            if len(validated_items) == 0:
                if pending_draft:
                    pending_draft.status = DraftStatus.DISCARDED.value
                    pending_draft.updated_at = datetime.now(UTC)
                draft_discarded = True
            else:
                subtotal = items_total(validated_items)
                new_total = subtotal - descuento(subtotal, effective_discount)
                existing_notes = pending_draft.notes if pending_draft else None
                new_notes = _notas_con_acuerdo(existing_notes, conv.order_notes)
                new_items_json = [it.model_dump(mode="json") for it in validated_items]
                if pending_draft:
                    pending_draft.status = DraftStatus.REPLACED.value
                    pending_draft.updated_at = datetime.now(UTC)
                    draft_id = pending_draft.draft_id
                    new_version = pending_draft.version + 1
                    leftovers_json = pending_draft.leftovers
                else:
                    draft_id = f"DRF-{uuid4().hex[:8].upper()}"
                    new_version = 1
                    leftovers_json = None
                nuevo_draft = DraftRecord(
                    draft_id=draft_id,
                    version=new_version,
                    conversation_id=conv.id,
                    customer_id=conv.customer_id,
                    channel=conv.channel,
                    items=new_items_json,
                    notes=new_notes,
                    total=new_total,
                    leftovers=leftovers_json,
                    status=DraftStatus.PENDING_CONFIRMATION.value,
                )
                session.add(nuevo_draft)
                updated_order_draft = OrderDraft(
                    draft_id=draft_id,
                    version=new_version,
                    customer_id=conv.customer_id,
                    channel=Channel(conv.channel),
                    items=validated_items,
                    notes=new_notes,
                    discount_percentage=effective_discount,
                    status=DraftStatus.PENDING_CONFIRMATION,
                )
        elif condiciones_cambiaron and pending_draft:
            if has_order_notes:
                pending_draft.notes = _notas_con_acuerdo(pending_draft.notes, clean_order_notes)
            if has_discount:
                subtotal = items_total([OrderItem.model_validate(item) for item in pending_draft.items])
                pending_draft.total = subtotal - descuento(subtotal, request.discount_percentage)

        # 3. Estado del agente antes de enviar y de confirmar la base: si falla, el rollback deja la conversación
        # derivada y sin mensaje enviado, y el operador puede volver a resolverla (NUNCA `operator_notes`).
        # Sin session.flush() previo para no tomar el lock exclusivo de SQLite durante llamadas externas.
        agent = get_agent()
        config = {"configurable": {"thread_id": str(conversation_id)}}
        update_data: dict[str, Any] = {}
        update_data["descuento_autorizado"] = effective_discount
        update_data["acuerdo_operativo"] = conv.order_notes
        if request.resolution_type:
            update_data["condicion_comercial"] = request.resolution_type
        if request.reactivate_bot:
            update_data["derivation_reason"] = None
            update_data["aclaraciones_seguidas"] = 0
            update_data["fallas"] = 0
        try:
            st = agent.graph.get_state(config)
            previous_values = deepcopy(st.values) if st else {}
            if draft_discarded:
                update_data["propuesta"] = None
                update_data["propuesta_pendiente_mostrar"] = False
            elif updated_order_draft is not None:
                update_data["propuesta"] = updated_order_draft.model_dump(mode="json")
                update_data["propuesta_pendiente_mostrar"] = True
            elif st and st.values.get("propuesta"):
                prop = dict(st.values["propuesta"])
                prop["discount_percentage"] = update_data["descuento_autorizado"]
                prop["notes"] = _notas_con_acuerdo(prop.get("notes"), conv.order_notes)
                update_data["propuesta"] = prop
                # También repara una compensación fallida: la base vuelve a ser la fuente de condiciones.
                if condiciones_cambiaron or prop != st.values["propuesta"]:
                    update_data["propuesta_pendiente_mostrar"] = True
            previous_update = {key: previous_values.get(key) for key in update_data}
            if update_data:
                agent.graph.update_state(config, update_data)
        except HTTPException:
            raise
        except Exception as exc:
            logger.exception("No se pudo actualizar el estado del agente para conversation_id=%s", conversation_id)
            raise HTTPException(
                status_code=500, detail="No se guardó la resolución: falló el estado del agente. Probá de nuevo."
            ) from exc

        # Si el operador editó el carrito y manda mensaje, adjuntamos el detalle actualizado para reconfirmación
        outgoing_msg = msg_text
        if outgoing_msg and updated_order_draft is not None:
            detalle = validation_service.build_proposal_detail(updated_order_draft)
            if detalle and detalle not in outgoing_msg:
                outgoing_msg = f"{outgoing_msg}\n\n{detalle}"

        # 4. Enviar a Telegram y persistir la transacción inmediatamente sin retener locks previos de SQLite.
        # Si Telegram o el commit fallan, revertimos las condiciones del agente además del rollback de la base.
        telegram_enviado = False
        try:
            if outgoing_msg and chat_id is not None:
                try:
                    telegram_service.get_client().send_message(chat_id, outgoing_msg)
                    telegram_enviado = True
                except Exception as exc:
                    logger.error("Error al enviar mensaje de operador a Telegram: %s", exc)
                    raise HTTPException(
                        status_code=502, detail=f"No se pudo enviar el mensaje a Telegram: {exc}"
                    ) from exc
            session.commit()
        except Exception as exc:
            session.rollback()
            try:
                agent.graph.update_state(config, previous_update)
            except Exception as restore_error:
                logger.exception("No se pudo restaurar el agente para conversation_id=%s", conversation_id)
                raise HTTPException(
                    status_code=503,
                    detail="La resolución no se completó y no se pudo restaurar el agente. Reintentá la resolución.",
                ) from restore_error
            if telegram_enviado:
                logger.warning(
                    "El mensaje de resolución ya salió por Telegram a %s pero falló el commit de conversation_id=%s",
                    chat_id,
                    conversation_id,
                )
            if isinstance(exc, HTTPException):
                raise
            logger.exception("No se pudo guardar la resolución para conversation_id=%s", conversation_id)
            raise HTTPException(status_code=500, detail="No se pudo guardar la resolución. Probá de nuevo.") from exc

        # 5. El mensaje del operador al historial, recién cuando salió: solo lo lee el dashboard y el agente
        if outgoing_msg:
            try:
                agent.graph.update_state(config, {"messages": [AIMessage(content=f"[Operador] {outgoing_msg}")]})
            except Exception:
                logger.warning(
                    "El mensaje del operador salió pero no quedó en el historial de conversation_id=%s",
                    conversation_id,
                    exc_info=True,
                )

    return get_conversation_detail(conversation_id)


def _con_zona(dt: datetime) -> datetime:
    """SQLite devuelve las fechas sin zona (se guardan en UTC); las del CSV la traen. Para ordenarlas juntas."""
    return dt if dt.tzinfo else dt.replace(tzinfo=UTC)


def _get_all_orders() -> list[dict[str, Any]]:
    """Órdenes de la base y las del CSV marcadas de solo lectura (RF-82, CA-139).

    La base es la fuente: solo sus órdenes se pueden cambiar de estado. Las del CSV (por ejemplo, de antes de usar
    la base, o `data_example/pedidos.csv` para CA-25) se siguen viendo, sin acciones.
    """
    with SessionLocal() as session:
        records = session.scalars(select(OrderRecord).where(OrderRecord.order_id.is_not(None))).all()
        orders = [
            {
                "order_id": r.order_id,
                "created_at": _con_zona(r.created_at),
                "customer_id": r.customer_id,
                "channel": r.channel,
                # Las líneas están en order_items desde la migración 1
                "items": [
                    {
                        "sku": line.sku,
                        "product_name": line.product_name,
                        "presentation": line.presentation,
                        "quantity": line.quantity,
                        "unit_price": line.unit_price,
                        "note": line.note,
                    }
                    for line in r.lines
                ],
                "notes": r.notes,
                "status": r.status,
                "stock_applied": r.stock_applied,
                "total": r.total,
                "discount_percentage": r.discount_percentage,
                "read_only": False,
            }
            for r in records
        ]

    en_la_base = {o["order_id"] for o in orders}
    orders.extend(
        {
            "order_id": o.order_id,
            "created_at": o.created_at,
            "customer_id": o.customer_id,
            "channel": o.channel.value if hasattr(o.channel, "value") else str(o.channel),
            "items": [it.model_dump() for it in o.items],
            "notes": o.notes,
            "status": o.status.value if hasattr(o.status, "value") else str(o.status),
            "stock_applied": False,
            "total": o.total,
            "discount_percentage": o.discount_percentage,
            "read_only": True,
        }
        for o in sheets_service.get_orders()
        if o.order_id not in en_la_base
    )
    return orders


def _require_development_mode() -> None:
    if get_settings().app_env != "development":
        raise HTTPException(
            status_code=403,
            detail="Las herramientas de prueba (Modo Demo y Reset) solo están habilitadas en APP_ENV=development.",
        )


def get_demo_status() -> dict[str, Any]:
    """Devuelve si el Modo Demo está activo y la configuración de herramientas dev/demo (RF-182, RF-186)."""
    from internal import cargar_demo_dashboard

    estado = dict(cargar_demo_dashboard.estado_demo())
    settings = get_settings()
    bot_username = (settings.demo_telegram_bot_username or "").strip().lstrip("@") or None
    mlflow_url = (settings.demo_mlflow_public_url or "").strip() or None
    estado["reset_enabled"] = bool(estado.get("dev_tools_enabled")) and not settings.demo_disable_reset
    estado["demo_auth_active"] = settings.demo_basic_auth_enabled
    estado["demo_telegram_bot"] = bot_username
    estado["demo_mlflow_url"] = mlflow_url
    return estado


def enable_demo_mode(ordenes: int = 600, semilla: int = 42) -> dict[str, int | bool]:
    """Activa el Modo Demo no destructivo en desarrollo sin pisar órdenes reales (RF-182)."""
    _require_development_mode()
    from internal import cargar_demo_dashboard

    return cargar_demo_dashboard.cargar_demo_no_destructivo(ordenes=ordenes, semilla=semilla)


def disable_demo_mode() -> dict[str, int | bool]:
    """Desactiva el Modo Demo borrando únicamente registros `DEMO-*` y conversaciones demo (RF-182)."""
    _require_development_mode()
    from internal import cargar_demo_dashboard

    return cargar_demo_dashboard.eliminar_demo()


def reset_dev_data(confirm: str) -> dict[str, int]:
    """Limpia SQLite local, checkpoints, CSV locales y Google Sheet 2 en desarrollo (RF-183)."""
    _require_development_mode()
    if get_settings().demo_disable_reset:
        raise HTTPException(
            status_code=403,
            detail="Reset deshabilitado en esta instancia demo (DEMO_DISABLE_RESET=true).",
        )
    if confirm.strip() != "BORRAR":
        raise HTTPException(
            status_code=422,
            detail="Confirmación inválida: enviá `confirm: 'BORRAR'` para vaciar los datos de prueba.",
        )
    from internal import cargar_demo_dashboard

    local_counts = cargar_demo_dashboard.limpiar_todo_local()
    sheets_counts = sheets_service.clear_orders_local_and_sheet()
    return {**local_counts, **sheets_counts}
