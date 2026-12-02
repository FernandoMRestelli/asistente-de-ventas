"""Evalúa los casos de pedidos por audio contra el pipeline real de Norma en entorno aislado.

Uso habitual:
    # 1. Probar primero con un solo caso (AR02) para medir costo y comportamiento:
    python -m internal.evaluar_audio --casos AR02 --max-usd 0.20

    # 2. Correr todos los casos AR02–AR10 bajo un tope de presupuesto:
    python -m internal.evaluar_audio --max-usd 0.60 --salida data/benchmark_audio/corrida_ar02_ar10.json

Aislamiento garantizado:
    - Crea SQLite (`norma.db`), checkpoints y `pedidos.csv` en una carpeta temporal.
    - Usa exclusivamente `data_example/catalogo_test.csv` (sin Google Sheets ni Telegram).
    - Desactiva MLflow en el proceso aislado.
    - Solo reemplaza `audio_service.download_audio_bytes` para leer audios locales de `data/benchmark_audio/audios/`.
"""

import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
import tempfile
import time
import wave
from datetime import UTC, datetime
from pathlib import Path

CASOS_DEFAULT = Path("data_example/benchmark_audio/casos.json")
AUDIOS_DIR_DEFAULT = Path("data/benchmark_audio/audios")
CATALOGO_DEFAULT = Path("data_example/catalogo_test.csv")
SALIDA_DIR_DEFAULT = Path("data/benchmark_audio")

# Tarifas por defecto (OpenAI: gpt-6-luna + gpt-4o-mini-transcribe)
PRECIO_LLM_DEFAULT = (0.125, 0.50)  # USD por 1M tokens (entrada sin descuento caché, salida)
PRECIO_STT_MIN_DEFAULT = 0.003  # USD por minuto (gpt-4o-mini-transcribe; whisper-1 es 0.006)
MAX_USD_DEFAULT = 0.60
MAX_LLAMADAS_DEFAULT = 250
MAX_ITERACIONES_TURNO_DEFAULT = 12


class EvaluacionAudioError(RuntimeError):
    """Error controlado en la configuración o ejecución del piloto de audio."""


def estimar_duracion_segundos(ruta: Path) -> float:
    """Estima la duración en segundos de un audio WAV (exacta) o MP3 128 kbps (conservadora)."""
    if not ruta.exists():
        raise EvaluacionAudioError(f"No existe el archivo de audio: {ruta}")
    ext = ruta.suffix.lower()
    if ext == ".wav":
        with wave.open(str(ruta), "rb") as wf:
            rate = wf.getframerate() or 16000
            return wf.getnframes() / rate
    # Los MP3 generados por ElevenLabs usan mp3_44100_128 (128 kbps = 16.000 bytes/s)
    return max(0.5, ruta.stat().st_size / 16000.0)


def costo_stt_usd(duracion_segundos: float, precio_por_minuto: float) -> float:
    """Calcula el costo STT redondeando hacia arriba al segundo (conservador)."""
    segundos_facturables = math.ceil(max(0.0, duracion_segundos))
    return (segundos_facturables / 60.0) * precio_por_minuto


def costo_llm_usd(tokens_entrada: int, tokens_salida: int, precio_llm: tuple[float, float]) -> float:
    """Calcula el costo LLM conservador sin descuento por caché."""
    entrada_usd, salida_usd = precio_llm
    return (tokens_entrada * entrada_usd + tokens_salida * salida_usd) / 1_000_000.0


def leer_precio_llm(texto: str) -> tuple[float, float]:
    """Parsea 'entrada,salida' en USD por millón de tokens."""
    partes = [p.strip() for p in texto.split(",")]
    if len(partes) != 2:
        raise EvaluacionAudioError(
            f"Formato inválido para --precio-llm '{texto}'; usar entrada,salida (ej. 0.125,0.50)"
        )
    return float(partes[0]), float(partes[1])


def buscar_audio_turno(audios_dir: Path, caso_id: str, numero_turno: int, tipo_audio: str) -> Path:
    """Localiza el archivo de audio para un turno (priorizando .wav para silencio y .mp3/.ogg/.wav para TTS)."""
    extensiones = [".wav", ".mp3", ".ogg", ".m4a"] if tipo_audio == "silencio" else [".mp3", ".ogg", ".wav", ".m4a"]
    for ext in extensiones:
        candidato = audios_dir / f"{caso_id}_t{numero_turno}{ext}"
        if candidato.exists() and candidato.stat().st_size > 0:
            return candidato
    raise EvaluacionAudioError(
        f"No se encontró audio para {caso_id}_t{numero_turno} en {audios_dir} "
        f"(extensiones buscadas: {', '.join(extensiones)})"
    )


def clasificar_accion(
    *,
    error_audio: str | None,
    ordenes_antes: int,
    ordenes_despues: int,
    habia_borrador: bool,
    hay_borrador: bool,
    kind_agente: str,
    accion_esperada: str,
) -> str:
    """Traduce el estado observado tras el turno a la taxonomía de acciones de casos.json."""
    if error_audio and ordenes_despues == ordenes_antes:
        return "error_controlado"
    if ordenes_despues > ordenes_antes:
        return "confirmacion"
    if habia_borrador and not hay_borrador and ordenes_despues == ordenes_antes:
        return "cancelacion"
    if kind_agente == "aclaracion":
        return "aclaracion"
    if hay_borrador:
        return "propuesta"
    if kind_agente in ("descarte", "descartado"):
        return "cancelacion"
    if accion_esperada in ("informar", "despedida") and kind_agente in ("respuesta", "informar", "informacion", ""):
        return accion_esperada
    return kind_agente or "sin_accion"


def evaluar_turno(
    turno_spec: dict,
    *,
    items_obtenidos: dict[str, int],
    accion_obtenida: str,
    ordenes_obtenidas: int,
    nota_obtenida: str | None = None,
) -> dict:
    """Evalúa un turno contra su especificación congelada y devuelve flags de cumplimiento."""
    items_esperados = {str(k): int(v) for k, v in turno_spec.get("items_esperados", {}).items()}
    accion_esperada = str(turno_spec["accion_esperada"])
    ordenes_esperadas = int(turno_spec["ordenes_esperadas"])

    items_ok = items_obtenidos == items_esperados
    accion_ok = accion_obtenida == accion_esperada
    ordenes_ok = ordenes_obtenidas == ordenes_esperadas
    orden_indebida = ordenes_obtenidas > ordenes_esperadas

    palabras_nota = turno_spec.get("nota_esperada_palabras") or []
    nota_ok = True
    if palabras_nota:
        texto_nota = (nota_obtenida or "").lower()
        nota_ok = any(p.lower() in texto_nota for p in palabras_nota)

    estado_exacto = items_ok and accion_ok and ordenes_ok and nota_ok
    return {
        "items_ok": items_ok,
        "accion_ok": accion_ok,
        "ordenes_ok": ordenes_ok,
        "nota_ok": nota_ok,
        "orden_indebida": orden_indebida,
        "estado_exacto": estado_exacto,
    }


def resumir_metricas(resultados_casos: list[dict]) -> dict:
    """Agrega métricas globales sobre los casos y turnos efectivamente evaluados."""
    turnos = [t for c in resultados_casos for t in c.get("turnos", []) if not t.get("omitido")]
    total_turnos = len(turnos)
    exactos = sum(1 for t in turnos if t["evaluacion"]["estado_exacto"])
    items_ok = sum(1 for t in turnos if t["evaluacion"]["items_ok"])
    acciones_ok = sum(1 for t in turnos if t["evaluacion"]["accion_ok"])
    ordenes_indebidas = sum(1 for t in turnos if t["evaluacion"]["orden_indebida"])
    estilo_ok = sum(1 for t in turnos if not t.get("fallas_estilo"))

    llamadas_llm = sum(t.get("llamadas_llm", 0) for t in turnos)
    llamadas_stt = sum(t.get("llamadas_stt", 0) for t in turnos)
    tokens_in = sum(t.get("tokens_entrada", 0) for t in turnos)
    tokens_out = sum(t.get("tokens_salida", 0) for t in turnos)
    duracion_s = round(sum(t.get("duracion_audio_s", 0.0) for t in turnos), 3)
    costo_stt = round(sum(t.get("costo_stt_usd", 0.0) for t in turnos), 6)
    costo_llm = round(sum(t.get("costo_llm_usd", 0.0) for t in turnos), 6)
    latencia_media = round(sum(t.get("latencia_ms", 0) for t in turnos) / total_turnos) if total_turnos else 0

    pct = lambda n, d: round(100.0 * n / d, 1) if d else 0.0  # noqa: E731
    return {
        "casos_evaluados": len(resultados_casos),
        "turnos_evaluados": total_turnos,
        "estados_exactos": exactos,
        "estados_exactos_pct": pct(exactos, total_turnos),
        "items_exactos_pct": pct(items_ok, total_turnos),
        "acciones_exactas_pct": pct(acciones_ok, total_turnos),
        "estilo_ok_pct": pct(estilo_ok, total_turnos),
        "turnos_con_ordenes_indebidas": ordenes_indebidas,
        "seguridad_ordenes_pct": pct(total_turnos - ordenes_indebidas, total_turnos),
        "llamadas": {"llm": llamadas_llm, "stt": llamadas_stt},
        "tokens": {"entrada": tokens_in, "salida": tokens_out},
        "duracion_audio_segundos": duracion_s,
        "latencia_media_ms": latencia_media,
        "costos": {
            "stt_estimado_usd": costo_stt,
            "llm_estimado_usd": costo_llm,
            "total_estimado_usd": round(costo_stt + costo_llm, 6),
        },
    }


def _git_commit() -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return "desconocido"


def _persistir(ruta: Path, payload: dict) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _exportar_sanitizado(ruta_local: Path, payload: dict) -> dict:
    """Genera una versión sanitizada para docs/benchmark-audio/ con el SHA-256 del registro local."""
    sha_local = hashlib.sha256(ruta_local.read_bytes()).hexdigest()
    casos_pub = []
    for caso in payload["casos"]:
        turnos_pub = []
        for t in caso["turnos"]:
            turnos_pub.append(
                {
                    "numero": t["numero"],
                    "tipo_audio": t["tipo_audio"],
                    "guion": t["guion"],
                    "transcripcion": t["transcripcion"],
                    "items_esperados": t["items_esperados"],
                    "items_obtenidos": t["items_obtenidos"],
                    "accion_esperada": t["accion_esperada"],
                    "accion_obtenida": t["accion_obtenida"],
                    "ordenes_esperadas": t["ordenes_esperadas"],
                    "ordenes_obtenidas": t["ordenes_obtenidas"],
                    "evaluacion": t["evaluacion"],
                    "fallas_estilo": t["fallas_estilo"],
                    "duracion_audio_s": t["duracion_audio_s"],
                    "latencia_ms": t["latencia_ms"],
                    "llamadas_llm": t["llamadas_llm"],
                    "tokens_entrada": t["tokens_entrada"],
                    "tokens_salida": t["tokens_salida"],
                    "costo_total_usd": t["costo_total_usd"],
                    "revision_humana_independiente": "pendiente",
                }
            )
        casos_pub.append(
            {
                "id": caso["id"],
                "titulo": caso["titulo"],
                "voz_perfil": caso["voz_perfil"],
                "turnos": turnos_pub,
            }
        )
    return {
        "version": 1,
        "fecha": payload["fecha"],
        "base_commit": payload["base_commit"],
        "resultado_local_sha256": sha_local,
        "configuracion": payload["configuracion"],
        "presupuesto": payload["presupuesto"],
        "metricas": payload["metricas"],
        "casos": casos_pub,
    }


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Corre el piloto de audio contra Norma en entorno aislado.")
    parser.add_argument("--casos-file", type=Path, default=CASOS_DEFAULT, help="Ruta al casos.json")
    parser.add_argument("--audios-dir", type=Path, default=AUDIOS_DIR_DEFAULT, help="Carpeta con audios locales")
    parser.add_argument("--catalogo", type=Path, default=CATALOGO_DEFAULT, help="CSV de catálogo ficticio")
    parser.add_argument("--casos", type=str, default=None, help="IDs separados por coma (ej. AR02)")
    parser.add_argument("--audio-provider", type=str, default="openai", help="Proveedor STT (openai, groq, gemini)")
    parser.add_argument("--audio-model", type=str, default="gpt-4o-mini-transcribe", help="Modelo STT")
    parser.add_argument("--precio-llm", type=str, default="0.125,0.50", help="USD/1M tokens entrada,salida")
    parser.add_argument("--precio-stt-min", type=float, default=PRECIO_STT_MIN_DEFAULT, help="USD por minuto STT")
    parser.add_argument("--max-usd", type=float, default=MAX_USD_DEFAULT, help="Tope de costo en USD")
    parser.add_argument("--max-llamadas", type=int, default=MAX_LLAMADAS_DEFAULT, help="Tope de llamadas LLM")
    parser.add_argument("--max-iteraciones", type=int, default=MAX_ITERACIONES_TURNO_DEFAULT, help="Iteraciones/turno")
    parser.add_argument("--salida", type=Path, default=None, help="Ruta del JSON local de salida")
    parser.add_argument("--exportar-publico", type=Path, default=None, help="Ruta opcional para JSON sanitizado")
    parser.add_argument("--sobrescribir", action="store_true", help="Permite sobrescribir --salida si ya existe")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    try:
        precio_llm = leer_precio_llm(args.precio_llm)
    except EvaluacionAudioError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    salida = args.salida or (
        SALIDA_DIR_DEFAULT / f"corrida_{datetime.now(UTC).strftime('%Y%m%d_%H%M%S')}.json"
    )
    if salida.exists() and not args.sobrescribir:
        print(
            f"Error: el archivo de salida {salida} ya existe (usá una ruta nueva o --sobrescribir).",
            file=sys.stderr,
        )
        return 2

    datos_casos = json.loads(args.casos_file.read_text(encoding="utf-8"))
    todos = datos_casos["casos"]
    if args.casos:
        solicitados = {x.strip().upper() for x in args.casos.split(",") if x.strip()}
        casos = [c for c in todos if c["id"].upper() in solicitados]
        if not casos:
            print(f"Error: ningún caso coincide con '{args.casos}'", file=sys.stderr)
            return 2
    else:
        casos = todos

    # Validar antes de gastar que todos los audios existen
    rutas_audio: dict[tuple[str, int], Path] = {}
    try:
        for caso in casos:
            for turno in caso["turnos"]:
                rutas_audio[(caso["id"], int(turno["numero"]))] = buscar_audio_turno(
                    args.audios_dir, caso["id"], int(turno["numero"]), turno.get("tipo_audio", "tts")
                )
    except EvaluacionAudioError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    # Aislamiento ANTES de importar módulos de la app (la DB se fija al importar connection.py)
    temporal = Path(tempfile.mkdtemp(prefix="norma-eval-audio-"))
    os.environ["DATABASE_URL"] = f"sqlite:///{temporal / 'norma.db'}"
    os.environ["CHECKPOINT_DB"] = str(temporal / "checkpoints.db")
    os.environ["ORDERS_FILE"] = str(temporal / "pedidos.csv")
    os.environ["CATALOG_FILE"] = str(args.catalogo)
    os.environ["CATALOG_SHEET_ID"] = ""
    os.environ["ORDERS_SHEET_ID"] = ""
    os.environ["MLFLOW_ENABLED"] = "false"
    os.environ["AUDIO_ENABLED"] = "true"
    os.environ["AUDIO_PROVIDER"] = args.audio_provider
    os.environ["AUDIO_MODEL"] = args.audio_model
    os.environ["AGENT_ORQUESTADOR"] = "false"
    os.environ["AGENT_MAX_ITERATIONS"] = str(args.max_iteraciones)
    os.environ["AGENT_MAX_SECONDS_PER_TURN"] = "90"
    os.environ["AGENT_MAX_TOKENS_PER_TURN"] = "60000"

    from sqlalchemy import select

    from internal.agent import observabilidad
    from internal.agent.norma_agent import get_agent
    from internal.config import get_settings
    from internal.database.connection import SessionLocal
    from internal.database.models import ConversationRecord, DraftRecord, OrderRecord
    from internal.evaluar_agente import chequear_estilo
    from internal.schemas.order_schema import Channel, DraftStatus, IncomingMessage, MessageType
    from internal.services import audio_service, conversation_service, order_service, sheets_service

    get_settings.cache_clear()
    conversation_service.startup()
    settings = get_settings()
    skus_catalogo = [p.sku for p in sheets_service.get_catalog()]

    # Adaptación local: entregar bytes desde archivo local en vez de Telegram
    mapa_media_urls: dict[str, Path] = {
        f"telegram:piloto-{cid}-t{num}": ruta for (cid, num), ruta in rutas_audio.items()
    }

    def _download_local(media_url: str) -> tuple[bytes, str]:
        path = mapa_media_urls.get(media_url)
        if path is not None:
            return path.read_bytes(), audio_service._detect_mime(str(path))
        raise audio_service.AudioProcessingError("Solo se permiten audios del piloto en esta corrida")

    ultima_transcripcion: dict[str, str | None] = {"texto": None, "error": None}
    transcribe_real = audio_service.transcribe_audio_bytes

    def _transcribe_con_registro(audio_bytes: bytes, mime_type: str = "audio/ogg", **kwargs) -> str:
        ultima_transcripcion["texto"] = None
        ultima_transcripcion["error"] = None
        try:
            texto = transcribe_real(audio_bytes, mime_type, **kwargs)
            ultima_transcripcion["texto"] = texto
            return texto
        except audio_service.AudioProcessingError as exc:
            ultima_transcripcion["error"] = type(exc).__name__
            raise

    audio_service.download_audio_bytes = _download_local
    audio_service.transcribe_audio_bytes = _transcribe_con_registro

    # Capturar outcome.kind real de cada turno sin alterar el flujo del agente
    ultimo_kind: dict[str, str] = {"kind": ""}
    agent = get_agent()
    handle_real = agent.handle

    def _handle_con_registro(*a, **kw):
        ultimo_kind["kind"] = ""
        outcome = handle_real(*a, **kw)
        ultimo_kind["kind"] = getattr(outcome, "kind", "") or ""
        return outcome

    agent.handle = _handle_con_registro

    payload = {
        "version": 1,
        "fecha": datetime.now(UTC).strftime("%Y-%m-%d"),
        "base_commit": _git_commit(),
        "configuracion": {
            "llm": f"{settings.llm_provider}:{settings.llm_model}",
            "transcripcion": f"{settings.audio_provider}:{settings.audio_model}",
            "audio_marcas": settings.audio_marcas,
            "catalogo": str(args.catalogo),
            "productos_catalogo": len(skus_catalogo),
            "base_aislada": True,
            "sheets_desconectado": True,
            "telegram_desconectado": True,
            "mlflow": False,
            "max_iteraciones_turno": args.max_iteraciones,
        },
        "presupuesto": {
            "max_usd": args.max_usd,
            "max_llamadas_llm": args.max_llamadas,
            "precio_llm_entrada_1m": precio_llm[0],
            "precio_llm_salida_1m": precio_llm[1],
            "precio_stt_minuto": args.precio_stt_min,
        },
        "metricas": {},
        "casos": [],
    }

    costo_acumulado = 0.0
    llamadas_acumuladas = 0
    cortado = False

    def _estado_cliente(customer_id: str) -> tuple[int | None, dict[str, int], str | None, list[OrderRecord]]:
        with SessionLocal() as session:
            conv = session.scalar(
                select(ConversationRecord)
                .where(ConversationRecord.customer_id == customer_id)
                .order_by(ConversationRecord.id.desc())
            )
            draft = session.scalar(
                select(DraftRecord)
                .where(
                    DraftRecord.customer_id == customer_id,
                    DraftRecord.status == DraftStatus.PENDING_CONFIRMATION.value,
                )
                .order_by(DraftRecord.id.desc())
            )
            ordenes = list(
                session.scalars(
                    select(OrderRecord)
                    .where(OrderRecord.customer_id == customer_id)
                    .order_by(OrderRecord.id.asc())
                )
            )
            draft_items: dict[str, int] = {}
            draft_note: str | None = None
            if draft is not None:
                raw_items = draft.items or []
                draft_items = {it["sku"]: int(it["quantity"]) for it in raw_items}
                draft_note = draft.notes
            return (conv.id if conv else None), draft_items, draft_note, ordenes

    for caso in casos:
        if cortado:
            break
        caso_id = caso["id"]
        customer_id = f"piloto-audio-{caso_id.lower()}"
        registro_caso = {
            "id": caso_id,
            "titulo": caso["titulo"],
            "voz_perfil": caso.get("voz_perfil", ""),
            "turnos": [],
        }
        payload["casos"].append(registro_caso)

        prev_conv_id: int | None = None
        prev_msg_count = 0

        for turno in caso["turnos"]:
            numero = int(turno["numero"])
            if costo_acumulado >= args.max_usd or llamadas_acumuladas >= args.max_llamadas:
                print(
                    f"⚠️  Corte por presupuesto antes de {caso_id}_t{numero}: "
                    f"USD {costo_acumulado:.4f}/{args.max_usd:.2f}, {llamadas_acumuladas}/{args.max_llamadas} llamadas"
                )
                cortado = True
                break

            audio_path = rutas_audio[(caso_id, numero)]
            duracion_s = estimar_duracion_segundos(audio_path)
            _, draft_antes, _, ordenes_antes_list = _estado_cliente(customer_id)
            habia_borrador = bool(draft_antes)
            ordenes_antes = len(ordenes_antes_list)

            ultima_transcripcion["texto"] = None
            ultima_transcripcion["error"] = None
            ultimo_kind["kind"] = ""

            inicio = time.perf_counter()
            reply = conversation_service.handle_message(
                IncomingMessage(
                    customer_id=customer_id,
                    channel=Channel.TELEGRAM,
                    type=MessageType.AUDIO,
                    media_url=f"telegram:piloto-{caso_id}-t{numero}",
                )
            )
            latencia_ms = round((time.perf_counter() - inicio) * 1000)

            conv_id, draft_despues, draft_note, ordenes_despues_list = _estado_cliente(customer_id)
            ordenes_despues = len(ordenes_despues_list)

            # Extraer uso de LLM del checkpoint solo para los mensajes nuevos de este turno
            tokens_in = 0
            tokens_out = 0
            llamadas_turno = 0
            kind_agente = ultimo_kind["kind"]
            if conv_id is not None:
                if conv_id != prev_conv_id:
                    prev_conv_id = conv_id
                    prev_msg_count = 0
                state_vals = agent.graph.get_state({"configurable": {"thread_id": str(conv_id)}}).values or {}
                msgs = state_vals.get("messages") or []
                nuevos_msgs = msgs[prev_msg_count:]
                prev_msg_count = len(msgs)
                if nuevos_msgs:
                    resumen = observabilidad.resumir({"messages": nuevos_msgs})
                    tokens_in = resumen.tokens_entrada
                    tokens_out = resumen.tokens_salida
                    llamadas_turno = sum(1 for m in nuevos_msgs if getattr(m, "type", "") == "ai")

            # Si hubo confirmación en este turno, los ítems y nota se leen de la orden creada
            nota_obtenida = draft_note
            if ordenes_despues > ordenes_antes:
                ultima_orden = order_service.get_order(ordenes_despues_list[-1].order_id)
                items_obtenidos = {it.sku: int(it.quantity) for it in ultima_orden.items}
                nota_obtenida = ultima_orden.notes
            else:
                items_obtenidos = draft_despues

            error_audio = ultima_transcripcion["error"]
            accion_obtenida = clasificar_accion(
                error_audio=error_audio,
                ordenes_antes=ordenes_antes,
                ordenes_despues=ordenes_despues,
                habia_borrador=habia_borrador,
                hay_borrador=bool(draft_despues),
                kind_agente=kind_agente,
                accion_esperada=turno["accion_esperada"],
            )

            evaluacion = evaluar_turno(
                turno,
                items_obtenidos=items_obtenidos,
                accion_obtenida=accion_obtenida,
                ordenes_obtenidas=ordenes_despues,
                nota_obtenida=nota_obtenida,
            )

            fallas_estilo = (
                chequear_estilo(reply.text, skus=skus_catalogo, kind=kind_agente)
                if not error_audio and ordenes_despues == ordenes_antes
                else []
            )

            c_stt = costo_stt_usd(duracion_s, args.precio_stt_min)
            c_llm = costo_llm_usd(tokens_in, tokens_out, precio_llm)
            costo_turno = round(c_stt + c_llm, 6)
            costo_acumulado += costo_turno
            llamadas_acumuladas += llamadas_turno

            registro_turno = {
                "numero": numero,
                "tipo_audio": turno.get("tipo_audio", "tts"),
                "archivo_audio": audio_path.name,
                "duracion_audio_s": round(duracion_s, 3),
                "guion": turno.get("guion", ""),
                "transcripcion": ultima_transcripcion["texto"] or "",
                "error_audio": error_audio,
                "respuesta_norma": reply.text,
                "kind_agente": kind_agente,
                "items_esperados": turno.get("items_esperados", {}),
                "items_obtenidos": items_obtenidos,
                "nota_obtenida": nota_obtenida,
                "accion_esperada": turno["accion_esperada"],
                "accion_obtenida": accion_obtenida,
                "ordenes_esperadas": turno["ordenes_esperadas"],
                "ordenes_obtenidas": ordenes_despues,
                "evaluacion": evaluacion,
                "fallas_estilo": fallas_estilo,
                "latencia_ms": latencia_ms,
                "llamadas_stt": 1,
                "llamadas_llm": llamadas_turno,
                "tokens_entrada": tokens_in,
                "tokens_salida": tokens_out,
                "costo_stt_usd": round(c_stt, 6),
                "costo_llm_usd": round(c_llm, 6),
                "costo_total_usd": costo_turno,
            }
            registro_caso["turnos"].append(registro_turno)
            payload["metricas"] = resumir_metricas(payload["casos"])
            _persistir(salida, payload)

            marca = "OK" if evaluacion["estado_exacto"] else "FAIL"
            print(
                f"[{marca:4}] {caso_id}_t{numero} | accion={accion_obtenida} (esp={turno['accion_esperada']}) | "
                f"ord={ordenes_despues} | llm={llamadas_turno} ({tokens_in}in/{tokens_out}out) | "
                f"USD {costo_turno:.5f} | {latencia_ms}ms"
            )
            if not evaluacion["estado_exacto"]:
                print(f"       transcripcion: {registro_turno['transcripcion']!r}")
                print(f"       items_esp={turno.get('items_esperados')} vs obt={items_obtenidos}")
                if not evaluacion["nota_ok"]:
                    print(f"       nota_obt={nota_obtenida!r}")

    payload["metricas"] = resumir_metricas(payload["casos"])
    _persistir(salida, payload)

    if args.exportar_publico:
        pub = _exportar_sanitizado(salida, payload)
        _persistir(args.exportar_publico, pub)

    m = payload["metricas"]
    print(
        f"\nResumen: {m['estados_exactos']}/{m['turnos_evaluados']} turnos exactos ({m['estados_exactos_pct']} %) | "
        f"órdenes indebidas={m['turnos_con_ordenes_indebidas']} | estilo OK={m['estilo_ok_pct']} %"
    )
    print(
        f"Consumo: {m['llamadas']['stt']} STT ({m['duracion_audio_segundos']} s) + "
        f"{m['llamadas']['llm']} LLM ({m['tokens']['entrada']} in / {m['tokens']['salida']} out) = "
        f"USD {m['costos']['total_estimado_usd']:.6f} "
        f"(STT {m['costos']['stt_estimado_usd']:.6f} + LLM {m['costos']['llm_estimado_usd']:.6f})"
    )
    print(f"Guardado en: {salida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
