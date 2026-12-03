"""Genera los audios del piloto de pedidos por voz usando ElevenLabs (o silencio local).

Uso habitual:
    # 1. Ver cuántos caracteres/créditos consumiría sin llamar a la API:
    python -m internal.generar_audios_piloto --dry-run

    # 2. Listar las voces disponibles en tu cuenta de ElevenLabs (requiere ELEVENLABS_API_KEY):
    python -m internal.generar_audios_piloto --listar-voces

    # 3. Probar primero con un solo caso (AR02):
    python -m internal.generar_audios_piloto --casos AR02 --voz voz_1=<VOICE_ID>

    # 4. Generar todos los casos usando un mapa local de voces (data/benchmark_audio/voces.json):
    python -m internal.generar_audios_piloto --voces-json data/benchmark_audio/voces.json

Los audios se guardan en `data/benchmark_audio/audios/` (ignorado por git) y no se regeneran si ya existen,
salvo que se pase `--forzar`. Nunca imprime ni persiste `ELEVENLABS_API_KEY`.
"""

import argparse
import hashlib
import json
import sys
import wave
from pathlib import Path

import httpx
from pydantic_settings import BaseSettings, SettingsConfigDict

CASOS_DEFAULT = Path("data_example/benchmark_audio/casos.json")
SALIDA_DEFAULT = Path("data/benchmark_audio/audios")
ELEVENLABS_BASE_URL = "https://api.elevenlabs.io/v1"
MODELO_DEFAULT = "eleven_multilingual_v2"
FORMATO_DEFAULT = "mp3_44100_128"
TIMEOUT_SECONDS = 45.0
MAX_CARACTERES_DEFAULT = 5000

VOICE_SETTINGS_DEFAULT = {
    "stability": 0.45,
    "similarity_boost": 0.75,
    "style": 0.30,
    "use_speaker_boost": True,
}


class GeneracionAudioError(RuntimeError):
    """Error controlado durante la preparación o generación de audios."""


def cargar_casos(ruta: Path) -> dict:
    """Carga el JSON de casos del piloto de audio."""
    data = json.loads(ruta.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("casos"), list):
        raise GeneracionAudioError(f"Formato inválido en {ruta}: falta la lista 'casos'")
    return data


def filtrar_casos(casos: list[dict], ids_csv: str | None) -> list[dict]:
    """Filtra la lista de casos por IDs separados por coma (ej. 'AR02,AR03')."""
    if not ids_csv:
        return casos
    solicitados = {item.strip().upper() for item in ids_csv.split(",") if item.strip()}
    disponibles = {c["id"].upper() for c in casos}
    desconocidos = sorted(solicitados - disponibles)
    if desconocidos:
        raise GeneracionAudioError(f"Casos desconocidos: {', '.join(desconocidos)}")
    return [c for c in casos if c["id"].upper() in solicitados]


def resolver_mapa_voces(voces_json: Path | None, voces_cli: list[str] | None) -> dict[str, str]:
    """Combina el archivo JSON de voces (si existe) con overrides `--voz perfil=voice_id`."""
    mapa: dict[str, str] = {}
    if voces_json:
        raw = json.loads(voces_json.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise GeneracionAudioError(f"El archivo de voces {voces_json} debe ser un objeto JSON")
        for perfil, voice_id in raw.items():
            if isinstance(perfil, str) and isinstance(voice_id, str) and voice_id.strip():
                mapa[perfil.strip()] = voice_id.strip()
    for entrada in voces_cli or []:
        if "=" not in entrada:
            raise GeneracionAudioError(f"Formato inválido para --voz '{entrada}'; usar perfil=voice_id")
        perfil, voice_id = entrada.split("=", 1)
        perfil, voice_id = perfil.strip(), voice_id.strip()
        if not perfil or not voice_id:
            raise GeneracionAudioError(f"Perfil o voice_id vacío en --voz '{entrada}'")
        mapa[perfil] = voice_id
    return mapa


def nombre_archivo_turno(caso_id: str, turno: dict, formato: str) -> str:
    """Devuelve el nombre de archivo de salida para un turno."""
    tipo = turno.get("tipo_audio", "tts")
    numero = int(turno["numero"])
    if tipo == "silencio":
        return f"{caso_id}_t{numero}.wav"
    ext = "mp3" if formato.startswith("mp3") else "ogg" if formato.startswith("opus") else "wav"
    return f"{caso_id}_t{numero}.{ext}"


def generar_wav_silencio(ruta: Path, duracion_segundos: float = 2.0, sample_rate: int = 16000) -> int:
    """Genera un archivo WAV silencioso (16-bit mono PCM) sin llamadas externas."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    n_frames = max(1, int(duracion_segundos * sample_rate))
    with wave.open(str(ruta), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(b"\x00\x00" * n_frames)
    return ruta.stat().st_size


def listar_voces_elevenlabs(api_key: str, http_client: httpx.Client | None = None) -> list[dict]:
    """Consulta las voces disponibles en la cuenta de ElevenLabs."""
    if not api_key:
        raise GeneracionAudioError("Falta la variable de entorno ELEVENLABS_API_KEY")
    client = http_client or httpx.Client(timeout=TIMEOUT_SECONDS)
    try:
        resp = client.get(f"{ELEVENLABS_BASE_URL}/voices", headers={"xi-api-key": api_key})
        resp.raise_for_status()
        data = resp.json()
        voces = data.get("voices", []) if isinstance(data, dict) else []
        return [
            {
                "voice_id": v.get("voice_id", ""),
                "name": v.get("name", ""),
                "category": v.get("category", ""),
                "labels": v.get("labels", {}) if isinstance(v.get("labels"), dict) else {},
            }
            for v in voces
            if isinstance(v, dict)
        ]
    except httpx.HTTPStatusError as exc:
        raise GeneracionAudioError(f"ElevenLabs devolvió HTTP {exc.response.status_code} al listar voces") from None
    except (httpx.HTTPError, ValueError) as exc:
        raise GeneracionAudioError(f"Error al consultar voces de ElevenLabs ({type(exc).__name__})") from None
    finally:
        if http_client is None:
            client.close()


def sintetizar_elevenlabs(
    texto: str,
    voice_id: str,
    api_key: str,
    *,
    modelo: str = MODELO_DEFAULT,
    formato: str = FORMATO_DEFAULT,
    voice_settings: dict | None = None,
    http_client: httpx.Client | None = None,
) -> bytes:
    """Llama a la API REST de ElevenLabs y devuelve los bytes de audio."""
    if not api_key:
        raise GeneracionAudioError("Falta la variable de entorno ELEVENLABS_API_KEY")
    if not texto.strip():
        raise GeneracionAudioError("El texto a sintetizar está vacío")
    url = f"{ELEVENLABS_BASE_URL}/text-to-speech/{voice_id}"
    headers = {"xi-api-key": api_key, "Accept": "audio/mpeg", "Content-Type": "application/json"}
    payload = {
        "text": texto,
        "model_id": modelo,
        "voice_settings": voice_settings or VOICE_SETTINGS_DEFAULT,
    }
    client = http_client or httpx.Client(timeout=TIMEOUT_SECONDS)
    try:
        resp = client.post(url, params={"output_format": formato}, headers=headers, json=payload)
        resp.raise_for_status()
        if not resp.content:
            raise GeneracionAudioError("ElevenLabs devolvió una respuesta de audio vacía")
        return resp.content
    except httpx.HTTPStatusError as exc:
        raise GeneracionAudioError(
            f"ElevenLabs devolvió HTTP {exc.response.status_code} al sintetizar audio"
        ) from None
    except httpx.HTTPError as exc:
        raise GeneracionAudioError(f"Error de red con ElevenLabs ({type(exc).__name__})") from None
    finally:
        if http_client is None:
            client.close()


def planificar_generacion(
    casos: list[dict],
    salida_dir: Path,
    mapa_voces: dict[str, str],
    *,
    formato: str = FORMATO_DEFAULT,
    forzar: bool = False,
    turnos_permitidos: set[int] | None = None,
) -> list[dict]:
    """Arma el plan de archivos a generar y cuántos caracteres se enviarían a ElevenLabs."""
    tareas: list[dict] = []
    for caso in casos:
        caso_id = caso["id"]
        perfil = caso.get("voz_perfil", "voz_1")
        voice_id = mapa_voces.get(perfil)
        for turno in caso["turnos"]:
            numero = int(turno["numero"])
            if turnos_permitidos is not None and numero not in turnos_permitidos:
                continue
            tipo = turno.get("tipo_audio", "tts")
            archivo = salida_dir / nombre_archivo_turno(caso_id, turno, formato)
            existe = archivo.exists() and archivo.stat().st_size > 0
            guion = turno.get("guion", "")
            caracteres = 0 if (tipo == "silencio" or (existe and not forzar)) else len(guion)
            tareas.append(
                {
                    "caso": caso_id,
                    "turno": numero,
                    "tipo_audio": tipo,
                    "voz_perfil": perfil,
                    "voice_id": voice_id,
                    "archivo": archivo,
                    "existe": existe,
                    "omitir": existe and not forzar,
                    "guion": guion,
                    "duracion_silencio_s": float(turno.get("duracion_silencio_s", 2.0)),
                    "caracteres": caracteres,
                }
            )
    return tareas


def ejecutar_generacion(
    tareas: list[dict],
    salida_dir: Path,
    *,
    api_key: str,
    modelo: str = MODELO_DEFAULT,
    formato: str = FORMATO_DEFAULT,
    max_caracteres: int = MAX_CARACTERES_DEFAULT,
    http_client: httpx.Client | None = None,
) -> dict:
    """Ejecuta las tareas planificadas, respetando caché y tope de caracteres."""
    total_caracteres = sum(t["caracteres"] for t in tareas)
    if total_caracteres > max_caracteres:
        raise GeneracionAudioError(
            f"La corrida requiere {total_caracteres} caracteres y supera --max-caracteres ({max_caracteres})"
        )

    faltan_voces = sorted(
        {t["voz_perfil"] for t in tareas if not t["omitir"] and t["tipo_audio"] != "silencio" and not t["voice_id"]}
    )
    if faltan_voces:
        raise GeneracionAudioError(
            f"Faltan voice_id para los perfiles: {', '.join(faltan_voces)}. "
            "Pasalos con --voz perfil=ID o --voces-json."
        )

    salida_dir.mkdir(parents=True, exist_ok=True)
    manifiesto_path = salida_dir / "manifiesto.json"
    manifiesto_previo: dict[str, dict] = {}
    if manifiesto_path.exists():
        try:
            prev = json.loads(manifiesto_path.read_text(encoding="utf-8"))
            if isinstance(prev, dict) and isinstance(prev.get("audios"), dict):
                manifiesto_previo = prev["audios"]
        except (ValueError, OSError):
            manifiesto_previo = {}

    generados = 0
    omitidos = 0
    caracteres_enviados = 0
    client = http_client or httpx.Client(timeout=TIMEOUT_SECONDS)

    try:
        for t in tareas:
            clave = f"{t['caso']}_t{t['turno']}"
            archivo: Path = t["archivo"]
            if t["omitir"]:
                omitidos += 1
                continue

            if t["tipo_audio"] == "silencio":
                n_bytes = generar_wav_silencio(archivo, duracion_segundos=t["duracion_silencio_s"])
                sha = hashlib.sha256(archivo.read_bytes()).hexdigest()
                manifiesto_previo[clave] = {
                    "archivo": archivo.name,
                    "tipo_audio": "silencio",
                    "modelo": "local-wav-silencio",
                    "voice_id": None,
                    "caracteres": 0,
                    "bytes": n_bytes,
                    "sha256": sha,
                }
                generados += 1
                continue

            audio_bytes = sintetizar_elevenlabs(
                t["guion"],
                t["voice_id"],
                api_key,
                modelo=modelo,
                formato=formato,
                http_client=client,
            )
            archivo.write_bytes(audio_bytes)
            sha = hashlib.sha256(audio_bytes).hexdigest()
            caracteres_enviados += len(t["guion"])
            manifiesto_previo[clave] = {
                "archivo": archivo.name,
                "tipo_audio": t["tipo_audio"],
                "modelo": modelo,
                "formato": formato,
                "voz_perfil": t["voz_perfil"],
                "voice_id": t["voice_id"],
                "caracteres": len(t["guion"]),
                "bytes": len(audio_bytes),
                "sha256": sha,
            }
            generados += 1
    finally:
        if http_client is None:
            client.close()

    resumen = {
        "generados": generados,
        "omitidos_cache": omitidos,
        "caracteres_enviados": caracteres_enviados,
        "audios": dict(sorted(manifiesto_previo.items())),
    }
    manifiesto_path.write_text(json.dumps(resumen, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return resumen


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Genera los audios del piloto con ElevenLabs y caché local.")
    parser.add_argument("--casos-file", type=Path, default=CASOS_DEFAULT, help="Ruta al casos.json")
    parser.add_argument("--salida-dir", type=Path, default=SALIDA_DEFAULT, help="Carpeta local de audios")
    parser.add_argument("--casos", type=str, default=None, help="IDs separados por coma (ej. AR02,AR03)")
    parser.add_argument("--turnos", type=str, default=None, help="Números de turno separados por coma (ej. 1)")
    parser.add_argument("--voces-json", type=Path, default=None, help="JSON local {voz_1: voice_id, ...}")
    parser.add_argument("--voz", action="append", default=[], help="Override perfil=voice_id (repetible)")
    parser.add_argument("--modelo", type=str, default=MODELO_DEFAULT, help="Modelo ElevenLabs")
    parser.add_argument("--formato", type=str, default=FORMATO_DEFAULT, help="Formato output_format de ElevenLabs")
    parser.add_argument("--max-caracteres", type=int, default=MAX_CARACTERES_DEFAULT, help="Tope de caracteres")
    parser.add_argument("--dry-run", action="store_true", help="Muestra el plan y créditos estimados sin llamar API")
    parser.add_argument("--forzar", action="store_true", help="Regenera archivos aunque ya existan en caché")
    parser.add_argument("--listar-voces", action="store_true", help="Lista las voces de tu cuenta ElevenLabs")
    return parser


class _ElevenLabsSettings(BaseSettings):
    """Lee ELEVENLABS_API_KEY desde variables de entorno o `.env`, igual que `internal/config.py`."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    elevenlabs_api_key: str = ""


def _resolver_api_key(env_file: Path | str = ".env") -> str:
    return _ElevenLabsSettings(_env_file=env_file).elevenlabs_api_key.strip()


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    api_key = _resolver_api_key()

    try:
        if args.listar_voces:
            voces = listar_voces_elevenlabs(api_key)
            for v in voces:
                etiquetas = ", ".join(f"{k}={val}" for k, val in v["labels"].items())
                print(f"{v['voice_id']}  {v['name']} ({v['category']})  [{etiquetas}]")
            print(f"\nTotal voces disponibles: {len(voces)}")
            return 0

        datos = cargar_casos(args.casos_file)
        casos = filtrar_casos(datos["casos"], args.casos)
        turnos_permitidos = (
            {int(x.strip()) for x in args.turnos.split(",") if x.strip()} if args.turnos else None
        )
        mapa_voces = resolver_mapa_voces(args.voces_json, args.voz)
        tareas = planificar_generacion(
            casos,
            args.salida_dir,
            mapa_voces,
            formato=args.formato,
            forzar=args.forzar,
            turnos_permitidos=turnos_permitidos,
        )

        total_chars = sum(t["caracteres"] for t in tareas)
        a_generar = [t for t in tareas if not t["omitir"]]

        if args.dry_run:
            for t in tareas:
                estado = "CACHE" if t["omitir"] else ("LOCAL" if t["tipo_audio"] == "silencio" else "TTS")
                voz_info = "-" if t["tipo_audio"] == "silencio" else f"{t['voz_perfil']}={t['voice_id'] or 'SIN_ID'}"
                print(
                    f"[{estado:5}] {t['caso']}_t{t['turno']}  {voz_info:28}  "
                    f"{t['caracteres']:3d} chars  {t['archivo']}"
                )
            print(
                f"\nTurnos totales: {len(tareas)} | A generar: {len(a_generar)} | "
                f"Caracteres a enviar a ElevenLabs: {total_chars} (tope: {args.max_caracteres})"
            )
            return 0

        resumen = ejecutar_generacion(
            tareas,
            args.salida_dir,
            api_key=api_key,
            modelo=args.modelo,
            formato=args.formato,
            max_caracteres=args.max_caracteres,
        )
        print(
            f"Listo: {resumen['generados']} generados, {resumen['omitidos_cache']} desde caché, "
            f"{resumen['caracteres_enviados']} caracteres enviados a ElevenLabs."
        )
        if any(t["tipo_audio"] == "tts_con_ruido" and not t["omitir"] for t in tareas):
            print(
                "Nota: AR10_t2 se generó limpio; podés reemplazarlo por una grabación con ruido ambiente "
                "o mezclarle ruido antes de correr el piloto."
            )
        return 0
    except GeneracionAudioError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
