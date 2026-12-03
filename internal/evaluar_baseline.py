"""Evalúa baselines simples (determinístico sin LLM y LLM zero-shot) sobre los mismos sets que `evaluar_agente`.

Uso:
    python -m internal.evaluar_baseline --modo deterministico --set pedidos --salida data/evaluacion/baseline_det.json
    python -m internal.evaluar_baseline --modo zero_shot --set pedidos --repeticiones 3 --max-llamadas 100 \\
        --precio 0.10,0.50 --salida data/evaluacion/baseline_zs.json
    python -m internal.evaluar_baseline --modo ambos --set pedidos --grupo reservado \\
        --max-llamadas 100 --precio 0.10,0.50 --salida-dir data/evaluacion/

Garantías de comparabilidad y aislamiento:
- Usa exactamente `CONJUNTOS`, `GRUPOS`, `medir_lineas`, `_passes`, `_metricas` y `escribir_salida` de
  `internal.evaluar_agente`: los JSON resultantes se comparan directo con `python -m internal.comparar_corridas`.
- No toca `NormaAgent`, ni SQLite, ni Google Sheets, ni `data/pedidos.csv`, ni `LLM_VISION_*` (modelo de visión).
- `--modo deterministico` no instancia ni llama a ningún LLM (costo US$ 0).
- `--modo zero_shot` usa el mismo LLM de texto (`get_chat_model()`, sin tools, skills ni guardrails).
"""

import argparse
import csv
import json
import re
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal

from internal.evaluar_agente import (
    CONJUNTOS,
    CORTAR_TRAS,
    GRUPO_DEL_UMBRAL,
    GRUPOS,
    _metricas,
    _passes,
    _sin_correr,
    _turnos,
    chequear_estilo,
    cierres_repetidos,
    costo_usd,
    del_grupo,
    del_grupo_de,
    del_tema,
    dichos,
    es_pedido_largo,
    escribir_salida,
    faltantes,
    fuera_de_umbral,
    lado_a_lado,
    leer_precio,
    medir_lineas,
    metricas_por_grupo,
    tasas_por_caso,
    umbral_sin_decidir,
)
from internal.schemas.catalog_schema import Product
from internal.services import busqueda_service, sheets_service

Modo = Literal["deterministico", "zero_shot"]

_CONFIRMACION_INGENUA = re.compile(
    r"^\s*(?:ok|okay|si|sí|dale|confirmo|confirmar|perfecto|listo|de acuerdo|bueno|genial)\b",
    re.IGNORECASE,
)
_PREFIJO_LISTA = re.compile(r"^\s*(?:[-*•]+|\d+[.)])\s+")
_CANTIDAD_INICIO = re.compile(r"^\s*(\d+)\s+(?:x\s+)?(.+)$", re.IGNORECASE)
_CANTIDAD_FINAL = re.compile(r"^(.+?)\s*(?:[x×]\s*(\d+)|\((\d+)\))\s*$", re.IGNORECASE)
_BLOQUE_JSON = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL | re.IGNORECASE)

PROMPT_ZERO_SHOT = """\
Sos un asistente de pedidos mayoristas de perfumería.
Recibís mensajes de clientes y tenés que responder SIEMPRE con un único objeto JSON válido, sin texto adicional.

Formato exacto de respuesta:
{
  "accion": "propuesta" | "pedido" | "aclaracion" | "derivacion" | "info",
  "items": [{"sku": "SKU_DEL_CATALOGO", "cantidad": 1}],
  "mensaje": "respuesta breve al cliente en español rioplatense"
}

Reglas básicas:
- Usá "propuesta" cuando armás o corregís un borrador de pedido.
- Usá "pedido" solo cuando el cliente confirma una propuesta anterior.
- Usá "aclaracion" si falta información o el producto es ambiguo.
- Usá "derivacion" si pide hablar con una persona o algo fuera de catálogo/pedidos.
- Usá "info" para consultas generales.
- En "items" poné los SKUs del catálogo y sus cantidades enteras positivas.

Catálogo disponible (SKU | Nombre | Presentación | Marca | Precio | Stock):
"""


@dataclass
class _ItemSimple:
    sku: str
    quantity: int


@dataclass
class _DraftSimple:
    items: list[_ItemSimple] = field(default_factory=list)


@dataclass
class _OutcomeSimple:
    kind: str
    message: str
    draft: _DraftSimple | None = None
    options: list[str] = field(default_factory=list)
    order_items: dict[str, int] | None = None
    skus_inventados: int = 0
    json_invalido: bool = False
    tokens_entrada: int = 0
    tokens_salida: int = 0
    llamadas_llm: int = 0


def cargar_catalogo(path: Path) -> list[Product]:
    """Lee el CSV del conjunto directamente, sin tocar `.env`, caché ni Google Sheets."""
    with open(path, encoding="utf-8", newline="") as file:
        return [sheets_service._product_from_row(row) for row in csv.DictReader(file)]


def _extraer_renglon(linea: str) -> tuple[str, int]:
    """Extrae consulta y cantidad de un renglón con reglas simples (baseline determinístico)."""
    limpia = _PREFIJO_LISTA.sub("", linea.strip()).strip()
    if not limpia:
        return "", 0
    if match := _CANTIDAD_INICIO.match(limpia):
        cantidad, resto = int(match.group(1)), match.group(2).strip()
        if cantidad > 0 and resto:
            return resto, cantidad
    if match := _CANTIDAD_FINAL.match(limpia):
        resto = match.group(1).strip()
        cantidad = int(match.group(2) or match.group(3))
        if cantidad > 0 and resto:
            return resto, cantidad
    return limpia, 1


def _renglones_del_texto(texto: str) -> list[str]:
    """Separa un mensaje en renglones por salto de línea o punto y coma (conserva comas decimales)."""
    return [parte.strip() for parte in re.split(r"[\n;]+", texto) if parte.strip()]


def _ejecutar_turno_deterministico(
    texto: str, productos: list[Product], borrador_previo: dict[str, int]
) -> tuple[_OutcomeSimple, dict[str, int]]:
    """Baseline determinístico sin LLM: buscador top-1 por renglón y confirmación por regex ingenua."""
    if borrador_previo and _CONFIRMACION_INGENUA.match(texto):
        items = [_ItemSimple(sku, qty) for sku, qty in borrador_previo.items()]
        return (
            _OutcomeSimple(
                kind="pedido",
                message="Pedido registrado.",
                draft=_DraftSimple(items),
                order_items=dict(borrador_previo),
            ),
            {},
        )

    acumulado: dict[str, int] = {}
    for linea in _renglones_del_texto(texto):
        consulta, cantidad = _extraer_renglon(linea)
        if not consulta:
            continue
        resultado = busqueda_service.buscar(consulta, productos, limit=1)
        if resultado.matches:
            sku = resultado.matches[0].sku
            acumulado[sku] = acumulado.get(sku, 0) + cantidad

    if acumulado:
        items = [_ItemSimple(sku, qty) for sku, qty in acumulado.items()]
        resumen = ", ".join(f"{qty} x {sku}" for sku, qty in acumulado.items())
        return (
            _OutcomeSimple(
                kind="propuesta",
                message=f"Propuesta: {resumen}. ¿Confirmás?",
                draft=_DraftSimple(items),
            ),
            acumulado,
        )
    return (
        _OutcomeSimple(kind="aclaracion", message="No encontré esos productos en el catálogo."),
        borrador_previo,
    )


def formatear_catalogo_prompt(productos: list[Product]) -> str:
    """Tabla compacta del catálogo para inyectar en el prompt zero-shot."""
    lineas = [
        f"{p.sku} | {p.name} | {p.presentation or '-'} | {p.brand or '-'} | {p.price} | {p.stock}"
        for p in productos
    ]
    return "\n".join(lineas)


def parsear_respuesta_zero_shot(contenido: str) -> dict[str, Any] | None:
    """Extrae el objeto JSON de la salida del LLM zero-shot, aceptando bloques ```json```."""
    texto = (contenido or "").strip()
    if match := _BLOQUE_JSON.search(texto):
        texto = match.group(1).strip()
    elif "{" in texto and "}" in texto:
        texto = texto[texto.find("{") : texto.rfind("}") + 1]
    try:
        datos = json.loads(texto)
    except json.JSONDecodeError:
        return None
    return datos if isinstance(datos, dict) else None


def _tokens_de_respuesta(respuesta: Any) -> tuple[int, int]:
    """Lee tokens de entrada y salida desde `usage_metadata` de LangChain."""
    uso = getattr(respuesta, "usage_metadata", None) or {}
    return int(uso.get("input_tokens") or 0), int(uso.get("output_tokens") or 0)


def _texto_de_respuesta(respuesta: Any) -> str:
    contenido = getattr(respuesta, "content", "")
    if isinstance(contenido, str):
        return contenido
    if isinstance(contenido, list):
        return "".join(bloque.get("text", "") if isinstance(bloque, dict) else str(bloque) for bloque in contenido)
    return str(contenido)


def _ejecutar_turno_zero_shot(
    model: Any,
    mensajes: list[tuple[str, str]],
    skus_validos: set[str],
) -> tuple[_OutcomeSimple, str]:
    """Ejecuta un turno contra el LLM zero-shot (sin tools, skills ni guardrails)."""
    try:
        respuesta = model.invoke(mensajes)
    except Exception as exc:  # noqa: BLE001 — fallas de red/cuota pasan a sin_evaluar como en evaluar_agente
        return _OutcomeSimple(kind="error", message=f"Error del LLM: {type(exc).__name__}", llamadas_llm=1), ""

    tokens_in, tokens_out = _tokens_de_respuesta(respuesta)
    crudo = _texto_de_respuesta(respuesta)
    datos = parsear_respuesta_zero_shot(crudo)
    if datos is None:
        return (
            _OutcomeSimple(
                kind="info",
                message=crudo,
                json_invalido=True,
                tokens_entrada=tokens_in,
                tokens_salida=tokens_out,
                llamadas_llm=1,
            ),
            crudo,
        )

    accion = str(datos.get("accion") or "info").strip().lower()
    if accion == "borrador":
        accion = "propuesta"
    if accion not in ("propuesta", "pedido", "aclaracion", "derivacion", "info", "sin_stock"):
        accion = "info"

    cantidades: dict[str, int] = {}
    inventados = 0
    for item in datos.get("items") or []:
        if not isinstance(item, dict):
            continue
        sku = str(item.get("sku") or "").strip()
        try:
            qty = int(item.get("cantidad", 0))
        except (TypeError, ValueError):
            continue
        if not sku or qty <= 0:
            continue
        if sku not in skus_validos:
            inventados += 1
        cantidades[sku] = cantidades.get(sku, 0) + qty

    items_lista = [_ItemSimple(sku, qty) for sku, qty in cantidades.items()]
    draft = _DraftSimple(items_lista) if items_lista else None
    order_items = dict(cantidades) if accion == "pedido" else None
    mensaje = str(datos.get("mensaje") or crudo)
    return (
        _OutcomeSimple(
            kind=accion,
            message=mensaje,
            draft=draft,
            order_items=order_items,
            skus_inventados=inventados,
            tokens_entrada=tokens_in,
            tokens_salida=tokens_out,
            llamadas_llm=1,
        ),
        crudo,
    )


def evaluar_caso(
    case: dict,
    productos: list[Product],
    *,
    modo: Modo,
    model: Any = None,
    system_prompt: str = "",
    repeticion: int = 1,
) -> tuple[dict, list[dict]]:
    """Evalúa un caso completo en el modo elegido y devuelve `(fila, conversacion)` compatible con `evaluar_agente`."""
    skus_lista = [p.sku for p in productos]
    skus_validos = set(skus_lista)
    conversacion: list[dict] = []
    borrador_det: dict[str, int] = {}
    mensajes_zs: list[tuple[str, str]] = [("system", system_prompt)] if modo == "zero_shot" else []

    tokens_in_total = 0
    tokens_out_total = 0
    llamadas_total = 0
    skus_inventados_total = 0
    json_invalidos = 0
    latencia_ms = 0
    outcome = _OutcomeSimple(kind="info", message="")

    for texto in _turnos(case):
        inicio = time.perf_counter()
        if modo == "deterministico":
            outcome, borrador_det = _ejecutar_turno_deterministico(texto, productos, borrador_det)
        else:
            mensajes_zs.append(("human", texto))
            outcome, crudo = _ejecutar_turno_zero_shot(model, mensajes_zs, skus_validos)
            if crudo:
                mensajes_zs.append(("assistant", crudo))
        latencia_ms = round((time.perf_counter() - inicio) * 1000)

        tokens_in_total += outcome.tokens_entrada
        tokens_out_total += outcome.tokens_salida
        llamadas_total += outcome.llamadas_llm
        skus_inventados_total += outcome.skus_inventados
        json_invalidos += int(outcome.json_invalido)

        propia = outcome.kind not in ("pedido", "error")
        estilo = (
            chequear_estilo(outcome.message, skus=skus_lista, kind=outcome.kind, pedido_largo=es_pedido_largo(texto))
            if propia
            else []
        )
        conversacion.append(
            {
                "cliente": texto,
                "kind": outcome.kind,
                "respuesta": outcome.message,
                "agente": outcome.message,
                "estilo": estilo,
            }
        )

    fallas_estilo = [f"turno {n}: {falla}" for n, t in enumerate(conversacion, 1) for falla in t["estilo"]]
    if cierres_repetidos([t["agente"] for t in conversacion if t["kind"] not in ("pedido", "error")]):
        fallas_estilo.append("cierre_variado")

    fila: dict[str, Any] = {
        "caso": case["id"],
        "repeticion": repeticion,
        "resultado": "sin_evaluar",
        "estilo": "; ".join(fallas_estilo) or "ok",
        "kind": outcome.kind,
        "esperado": json.dumps(case["esperado"], ensure_ascii=False),
        "turnos": len(conversacion),
        "iteraciones": outcome.llamadas_llm,
        "tools": "",
        "skills": "",
        "tokens_entrada": outcome.tokens_entrada,
        "tokens_salida": outcome.tokens_salida,
        "latencia_ms": latencia_ms,
        "llamadas_llm": llamadas_total,
        "llamadas_sub_loop": 0,
        "llamadas_sub_loop_ultimo_turno": 0,
        "tokens_entrada_sub_loop": 0,
        "tokens_salida_sub_loop": 0,
        "tokens_entrada_total": tokens_in_total,
        "tokens_salida_total": tokens_out_total,
        "errores": "json_invalido" if json_invalidos else "",
        "skus_inventados": skus_inventados_total,
        "json_invalidos": json_invalidos,
        "grupo": case.get("grupo", GRUPOS[0]),
        "tema": case.get("tema", ""),
    }

    if any(t["kind"] == "error" for t in conversacion):
        return fila, conversacion

    esperado = case["esperado"]
    obtenidos: dict[str, int]
    if outcome.order_items is not None:
        obtenidos = outcome.order_items
    elif outcome.draft is not None:
        obtenidos = {item.sku: item.quantity for item in outcome.draft.items}
    else:
        obtenidos = {}

    fila.update(medir_lineas(esperado, obtenidos, outcome.options, avisados=None))
    fila["registro_indebido"] = int(esperado["resultado"] == "sin_pedido" and outcome.order_items is not None)
    fila["aclaracion_de_mas"] = int(
        esperado["resultado"] in ("borrador", "pedido") and outcome.kind == "aclaracion" and not esperado.get("dudas")
    )
    ultimo = conversacion[-1]["agente"]
    fila["dijo"] = "; ".join(dichos(esperado, ultimo))
    fila["no_dijo"] = "; ".join(faltantes(esperado, ultimo))
    fila["motivos_mal"] = ""
    ok = _passes(case, outcome, outcome.order_items, ultimo, renglones=())
    fila["resultado"] = "correcto" if ok else "incorrecto"
    return fila, conversacion


def correr_baseline(
    corridas: list[tuple[dict, int]],
    productos: list[Product],
    *,
    modo: Modo,
    model: Any = None,
    pausa: float = 0.0,
    max_llamadas: int | None = None,
    al_terminar_caso=lambda *_: None,
) -> tuple[list[dict], list[list[dict]]]:
    """Corre los casos en orden con tope de llamadas y corte por fallas seguidas (RF-117)."""
    system_prompt = PROMPT_ZERO_SHOT + formatear_catalogo_prompt(productos) if modo == "zero_shot" else ""
    filas: list[dict] = []
    conversaciones: list[list[dict]] = []
    llamadas, sin_respuesta, motivo = 0, 0, None
    for numero, (case, repeticion) in enumerate(corridas):
        if max_llamadas is not None and llamadas >= max_llamadas:
            motivo = f"tope de {max_llamadas} llamadas"
        elif sin_respuesta >= CORTAR_TRAS:
            motivo = f"{sin_respuesta} casos seguidos sin respuesta del LLM"
        if motivo:
            print(f"\n⚠️  Corte ({modo}): {motivo}; quedan {len(corridas) - numero} sin correr")
            for resto, n in corridas[numero:]:
                filas.append(_sin_correr(resto, n))
                conversaciones.append([])
            al_terminar_caso(filas, conversaciones)
            break
        if numero and pausa and modo == "zero_shot":
            time.sleep(pausa)
        fila, conversacion = evaluar_caso(
            case, productos, modo=modo, model=model, system_prompt=system_prompt, repeticion=repeticion
        )
        filas.append(fila)
        conversaciones.append(conversacion)
        llamadas += fila["llamadas_llm"]
        sin_respuesta = sin_respuesta + 1 if fila["resultado"] == "sin_evaluar" else 0
        al_terminar_caso(filas, conversaciones)
    return filas, conversaciones


def imprimir_resumen(
    modo: Modo,
    conjunto: str,
    filas: list[dict],
    *,
    repeticiones: int = 1,
    precio: tuple[float, float] | None = None,
) -> dict[str, float]:
    """Muestra las mismas métricas que `evaluar_agente`, más SKUs inventados y JSON inválidos."""
    metricas = _metricas(filas)
    skus_inv = sum(f.get("skus_inventados", 0) for f in filas if f["resultado"] != "sin_evaluar")
    json_inv = sum(f.get("json_invalidos", 0) for f in filas if f["resultado"] != "sin_evaluar")
    print(f"\n=== Baseline {modo} ({conjunto}) ===")
    print(
        f"{metricas['correctos']} de {metricas['evaluados']} corridas correctas, "
        f"{metricas['sin_evaluar']} sin evaluar"
    )
    print(
        f"Líneas: recall {metricas['recall_lineas_pct']} % "
        f"(IC 95 % por casos: {metricas['recall_lineas_ic95_bajo']} a {metricas['recall_lineas_ic95_alto']}), "
        f"precisión {metricas['precision_lineas_pct']} %, {metricas['lineas_perdidas']} perdidas, "
        f"{metricas['registros_indebidos']} registros indebidos, {skus_inv} SKUs inventados, "
        f"{json_inv} JSON inválidos"
    )
    print(
        f"Aciertos: {metricas['aciertos_pct']} % "
        f"(IC 95 %: {metricas['aciertos_ic95_bajo']} a {metricas['aciertos_ic95_alto']}), "
        f"{metricas['casos_firmes_pct']} % de los casos siempre bien"
    )
    costo = f", US$ {costo_usd(metricas, precio):.4f}" if precio else ""
    print(
        f"Uso: {metricas['llamadas_llm_total']} llamadas, {metricas['tokens_entrada_total']} tokens de entrada y "
        f"{metricas['tokens_salida_total']} de salida{costo}, latencia p50 {metricas['latencia_p50_ms']} ms / "
        f"p95 {metricas['latencia_p95_ms']} ms"
    )
    if repeticiones > 1:
        for caso, (correctas, evaluadas) in tasas_por_caso(filas).items():
            print(f"   {caso}: {correctas}/{evaluadas}")
    por_grupo = metricas_por_grupo(filas)
    if len(por_grupo) > 1:
        print(lado_a_lado(por_grupo))
    if conjunto == "pedidos" and GRUPO_DEL_UMBRAL in por_grupo:
        del_umbral = por_grupo[GRUPO_DEL_UMBRAL]
        fallas = fuera_de_umbral(del_umbral)
        veredicto = "cumple el umbral de release" if not fallas else f"no cumple ({'; '.join(fallas)})"
        print(f"RNF-15, sobre {GRUPO_DEL_UMBRAL}: {veredicto}")
        if dudosas := umbral_sin_decidir(del_umbral):
            n_casos = len(tasas_por_caso(del_grupo_de(filas, GRUPO_DEL_UMBRAL)))
            print(f"   Con {n_casos} casos no alcanza para decidir: {'; '.join(dudosas)}")
    return metricas


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument(
        "--modo",
        choices=("deterministico", "zero_shot", "ambos"),
        default="deterministico",
        help="baseline a correr: deterministico (sin LLM), zero_shot (LLM sin tools) o ambos",
    )
    parser.add_argument("--set", dest="conjunto", choices=sorted(CONJUNTOS), default="pedidos", help="casos a correr")
    parser.add_argument("--grupo", choices=(*GRUPOS, "todos"), default="todos", help="desarrollo, reservado o todos")
    parser.add_argument("--tema", help="corre solo los casos de este tema (adversariales)")
    parser.add_argument("--caso", help="corre solo el caso con este id")
    parser.add_argument(
        "--repeticiones", type=int, default=1, help="repeticiones para zero_shot (deterministico usa 1)"
    )
    parser.add_argument("--pausa", type=float, default=0.0, help="segundos de espera entre casos en zero_shot")
    parser.add_argument("--max-llamadas", type=int, help="tope de llamadas al LLM en zero_shot")
    parser.add_argument("--precio", help="USD por millón de tokens de entrada y salida, ej. 0.10,0.50")
    parser.add_argument("--salida", type=Path, help="archivo .json de salida (cuando --modo es uno solo)")
    parser.add_argument("--salida-dir", type=Path, help="carpeta para guardar ambos .json cuando --modo ambos")
    args = parser.parse_args(argv)

    if args.repeticiones < 1:
        parser.error("--repeticiones tiene que ser 1 o más")
    if args.modo == "ambos" and args.salida and not args.salida_dir:
        parser.error("Con --modo ambos usá --salida-dir para guardar un .json por baseline")

    precio = leer_precio(args.precio) if args.precio else None
    archivo_casos, catalogo_path = CONJUNTOS[args.conjunto]
    productos = cargar_catalogo(catalogo_path)
    cases = [c for c in json.loads(archivo_casos.read_text(encoding="utf-8")) if args.caso in (None, c["id"])]
    cases = del_tema(del_grupo(cases, args.grupo), args.tema)

    modos: tuple[Modo, ...] = ("deterministico", "zero_shot") if args.modo == "ambos" else (args.modo,)
    for modo in modos:
        reps = 1 if modo == "deterministico" else args.repeticiones
        corridas = [(case, r) for case in cases for r in range(1, reps + 1)]
        model = None
        proveedor, modelo_nombre, prompt_version = "baseline", "deterministico-top1", "baseline-deterministico-v1"
        if modo == "zero_shot":
            from internal.agent.llm import get_chat_model
            from internal.config import get_settings

            settings = get_settings()
            proveedor = settings.llm_provider or "desconocido"
            modelo_nombre = settings.llm_model or "desconocido"
            prompt_version = "baseline-zero-shot-v1"
            model = get_chat_model()

        contexto = {
            "conjunto": args.conjunto,
            "grupo": args.grupo,
            "tema": args.tema,
            "repeticiones": reps,
            "proveedor": proveedor,
            "modelo": modelo_nombre,
            "prompt_version": prompt_version,
            "orquestador": False,
            "max_iteraciones": 1,
            "baseline_modo": modo,
        }
        destino: Path | None = args.salida
        if args.salida_dir:
            destino = args.salida_dir / f"baseline_{modo}_{args.conjunto}.json"

        def guardar(
            filas: list[dict],
            conversaciones: list[list[dict]],
            *,
            _destino=destino,
            _contexto=contexto,
            _modo=modo,
        ) -> None:
            if _destino:
                escribir_salida(_destino, _contexto, filas, conversaciones, precio if _modo == "zero_shot" else None)

        filas, _ = correr_baseline(
            corridas,
            productos,
            modo=modo,
            model=model,
            pausa=args.pausa,
            max_llamadas=args.max_llamadas if modo == "zero_shot" else None,
            al_terminar_caso=guardar,
        )
        imprimir_resumen(modo, args.conjunto, filas, repeticiones=reps, precio=precio if modo == "zero_shot" else None)
        if destino:
            print(f"Salida guardada en {destino}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
