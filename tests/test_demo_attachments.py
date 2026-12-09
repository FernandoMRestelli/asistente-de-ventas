"""Audio/fotos de la demo: lectores falsos, grafo real y ningún consumo de API."""

import base64
import io
import json
import shutil
import subprocess
import wave
from uuid import uuid4

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from PIL import Image

from internal.agent import norma_agent
from internal.config import get_settings
from internal.demo_context import UPLOAD_REFERENCE, current_demo, uploaded_media
from internal.main import app
from internal.schemas.vision_schema import ImagenLeida
from internal.services import audio_service, demo_media_service, sheets_service, vision_service
from internal.services.demo_session_service import COOKIE, DemoSessions
from tests.test_agent_graph import ModeloGuionado, _ai, _call
from tests.test_demo_web_chat import HEADERS, send, start

REAL_FFMPEG = shutil.which("ffmpeg")


@pytest.fixture(autouse=True)
def demo(monkeypatch, tmp_path):
    monkeypatch.setenv("PUBLIC_DEMO_ENABLED", "true")
    monkeypatch.setenv("PUBLIC_DEMO_DIR", str(tmp_path / "adjuntos"))
    monkeypatch.setenv("AUDIO_ENABLED", "true")
    monkeypatch.setenv("AUDIO_PROVIDER", "openai")
    monkeypatch.setenv("AUDIO_API_KEY", "clave-ficticia")
    monkeypatch.setenv("LLM_VISION_PROVIDER", "openai")
    monkeypatch.setenv("LLM_VISION_MODEL", "lector-ficticio")
    monkeypatch.setenv("LLM_VISION_API_KEY", "clave-ficticia")
    monkeypatch.setattr(demo_media_service.shutil, "which", lambda _: "/usr/bin/ffmpeg")
    monkeypatch.setattr(norma_agent, "get_chat_model", lambda: pytest.fail("No llamar al modelo sin guion"))
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()
    assert current_demo.get() is None
    assert uploaded_media(UPLOAD_REFERENCE) is None


def png(size=(24, 24), color="white"):
    output = io.BytesIO()
    Image.new("RGB", size, color).save(output, "PNG")
    return output.getvalue()


def payload(kind="image", data=None, mime=None, request_id=None, caption=""):
    return {
        "request_id": request_id or str(uuid4()),
        "kind": kind,
        "mime": mime or ("image/png" if kind == "image" else "audio/wav"),
        "data": base64.b64encode(png() if data is None else data).decode(),
        "caption": caption,
    }


def upload(web, data):
    return web.post("/demo/api/attachments", headers=HEADERS, json=data)


def test_audio_imagen_modificacion_confirmacion_y_aislamiento(monkeypatch):
    """CA-337/CA-339: lectores falsos + grafo real; audio corrige y confirma, otro visitante no ve el pedido."""
    first, second = start(), start()
    sessions = DemoSessions()
    sku = sessions.run(
        first.cookies.get(COOKIE), lambda: next(p.sku for p in sheets_service.get_catalog() if p.stock > 4)
    )
    model = ModeloGuionado(
        _ai(_call("leer_skill", nombre="tomar_pedido"), _call("search_products", query=sku)),
        _ai(
            _call(
                "respond_to_customer",
                kind="propuesta",
                message="¿Confirmás estas dos unidades?",
                propuesta=[{"sku": sku, "quantity": 2, "renglon": 1}],
            )
        ),
        _ai(_call("leer_skill", nombre="tomar_pedido"), _call("search_products", query=sku)),
        _ai(
            _call(
                "respond_to_customer",
                kind="propuesta",
                message="Lo cambio a tres. ¿Confirmás?",
                propuesta=[{"sku": sku, "quantity": 3, "renglon": 1}],
            )
        ),
    )
    monkeypatch.setattr(norma_agent, "get_chat_model", lambda: model)
    images, audios = [], []

    def read(data):
        images.append(data)
        assert current_demo.get().settings.catalog_sheet_id is None
        return vision_service.Lectura(
            "openai",
            "lector-ficticio",
            ImagenLeida(legible=True, tipo="lista_pedido", texto=f"2 {sku}"),
            "",
            0.1,
            tokens_entrada=125,
            tokens_salida=40,
        )

    transcript = iter(["Mejor poneme tres", "confirmar"])

    def transcribe(data, mime):
        assert mime == "audio/wav"
        audios.append(data)
        return next(transcript)

    monkeypatch.setattr(vision_service, "leer_imagen", read)
    monkeypatch.setattr(audio_service, "transcribe_audio_bytes", transcribe)
    monkeypatch.setattr(demo_media_service, "normalize_audio", lambda data, mime: (data, 2.5))
    photo = payload()
    result = upload(first, photo)
    assert result.status_code == 200, result.text
    assert "2 x" in result.json()["reply"], str(model.recibidos[-1])
    repeated = upload(first, photo).json()
    assert repeated["reply"] == result.json()["reply"]
    assert repeated["session"]["remaining_turns"] == result.json()["session"]["remaining_turns"]
    assert len(images) == 1
    assert not any(o["own"] for o in first.get("/demo/api/dashboard").json()["orders"])
    change = upload(first, payload("audio", b"audio-sintetico"))
    assert change.status_code == 200, change.text
    assert "3 x" in change.json()["reply"]
    assert not any(o["own"] for o in first.get("/demo/api/dashboard").json()["orders"])
    assert upload(first, payload("audio", b"confirmacion-sintetica")).status_code == 200
    orders = [o for o in first.get("/demo/api/dashboard").json()["orders"] if o["own"]]
    assert len(orders) == 1 and "3 x" in orders[0]["items_summary"]
    assert not any(o["own"] for o in second.get("/demo/api/dashboard").json()["orders"])
    assert second.get("/demo/api/messages").json() == []
    assert len(audios) == 2
    history = first.get("/demo/api/messages").json()
    assert history[0]["content"] == "[Imagen enviada]"
    assert history[1]["content"] == "[Audio enviado]"
    traces = first.get("/demo/api/traces").json()["traces"]
    assert traces[0]["media"]["input_tokens"] == 125
    assert traces[0]["media"]["output_tokens"] == 40
    assert traces[0]["media"]["status"] == "completed"
    assert traces[1]["media"]["audio_seconds"] == 2.5
    assert traces[-1]["via"] == "confirmar_directo"
    assert traces[-1]["media"]["status"] == "completed"
    assert second.get("/demo/api/traces").json()["traces"] == []
    assert sku not in json.dumps(traces)
    folder = sessions.root / sessions.identifier(first.cookies.get(COOKIE))
    assert not any(p.suffix in {".png", ".jpg", ".wav", ".webm"} for p in folder.rglob("*"))
    assert first.post("/demo/api/end", headers=HEADERS, json={}).status_code == 200
    assert not folder.exists()
    assert upload(first, photo).status_code == 410


@pytest.mark.parametrize(
    "change",
    [
        {"data": base64.b64encode(png(color="black")).decode()},
        {"caption": "otra instrucción"},
        {"kind": "audio", "mime": "audio/wav", "data": base64.b64encode(b"otro").decode()},
    ],
)
def test_reintento_cambia_archivo_epigrafe_o_tipo(monkeypatch, change):
    """CA-339: UUID con otro contenido se rechaza antes de otro lector o cargo."""
    web = start()
    calls = []
    monkeypatch.setattr(
        vision_service,
        "leer_imagen",
        lambda data: (calls.append(data) or vision_service.Lectura("openai", "falso", None, "", 0, error="ilegible")),
    )
    original = payload()
    before = web.get("/demo/api/session").json()["remaining_turns"]
    assert upload(web, original).status_code == 200
    assert upload(web, original).status_code == 200
    assert upload(web, {**original, **change}).status_code == 409
    assert len(calls) == 1
    assert web.get("/demo/api/session").json()["remaining_turns"] == before - 1
    assert web.get("/demo/api/traces").json()["traces"][0]["media"]["status"] == "error"


@pytest.mark.parametrize(
    "change,status",
    [
        ({"data": "!no-base64"}, 422),
        ({"data": ""}, 422),
        ({"mime": "image/svg+xml"}, 415),
        ({"kind": "video"}, 422),
        ({"media_url": "https://example.com/private"}, 422),
        ({"customer_id": "ajeno"}, 422),
        ({"caption": "x" * 4001}, 422),
        ({"request_id": "no-uuid"}, 422),
        ({"data": base64.b64encode(b"not-an-image").decode()}, 422),
        ({"data": base64.b64encode(png((4000, 3100))).decode()}, 422),
        ({"mime": "image/jpeg"}, 422),
    ],
)
def test_rechazos_antes_del_lector(monkeypatch, change, status):
    """CA-338: contrato, contenido real y dimensiones antes de pagar o gastar turno."""
    web = start()
    before = web.get("/demo/api/session").json()["remaining_turns"]
    monkeypatch.setattr(vision_service, "leer_imagen", lambda _: pytest.fail("No leer archivo inválido"))
    assert upload(web, {**payload(), **change}).status_code == status
    assert web.get("/demo/api/session").json()["remaining_turns"] == before


def test_cookie_origen_tamano_y_capacidades(monkeypatch):
    """CA-338/CA-339: sesión/origen, tamaños por tipo y lector apagado sin llamada paga."""
    web = start()
    assert (
        TestClient(app, base_url="https://demo.test")
        .post("/demo/api/attachments", headers=HEADERS, json=payload())
        .status_code
        == 410
    )
    assert (
        web.post(
            "/demo/api/attachments", headers={**HEADERS, "Origin": "https://ajeno.test"}, json=payload()
        ).status_code
        == 403
    )
    assert web.post("/demo/api/attachments", headers=HEADERS, content=b"x" * (7 * 1024 * 1024 + 1)).status_code == 413
    assert upload(web, payload("audio", b"x" * (2 * 1024 * 1024 + 1))).status_code == 413
    assert upload(web, payload("image", b"x" * (5 * 1024 * 1024 + 1))).status_code == 413
    caps = web.get("/demo/api/capabilities").json()
    assert caps["audio"] and caps["image"]
    assert "clave" not in json.dumps(caps)
    monkeypatch.setenv("AUDIO_ENABLED", "false")
    monkeypatch.setenv("LLM_VISION_PROVIDER", "")
    get_settings.cache_clear()
    caps = web.get("/demo/api/capabilities").json()
    assert not caps["audio"] and not caps["image"]
    assert upload(web, payload()).status_code == 503
    assert upload(web, payload("audio", b"audio")).status_code == 503


def test_cupo_agotado_evade_lectores_y_limite_concurrencia(monkeypatch):
    """CA-339: el cupo se aplica antes del proveedor y medios comparten el límite con texto."""
    from internal.api import demo as api

    monkeypatch.setenv("PUBLIC_DEMO_MAX_TURNS", "1")
    get_settings.cache_clear()
    web = start()
    assert send(web, "Contame un chiste").status_code == 200
    monkeypatch.setattr(vision_service, "leer_imagen", lambda _: pytest.fail("No consumir cuota agotada"))
    assert upload(web, payload()).status_code == 429
    assert api._turns.acquire(False) and api._turns.acquire(False)
    try:
        assert upload(web, payload()).status_code == 429
    finally:
        api._turns.release()
        api._turns.release()


def test_audio_decodificacion_rechaza_corrupcion_y_duracion(monkeypatch):
    """CA-338: duración se calcula con PCM decodificado, nunca con la del navegador."""
    for output, status in [(b"", 422), (b"x" * (61 * 32000), 422)]:
        monkeypatch.setattr(
            subprocess, "run", lambda *a, output=output, **k: subprocess.CompletedProcess(a, 0, output, b"")
        )
        with pytest.raises(HTTPException) as error:
            demo_media_service.normalize_audio(b"entrada")
        assert error.value.status_code == status

    def corrupt(*args, **kwargs):
        raise subprocess.CalledProcessError(1, args[0])

    monkeypatch.setattr(subprocess, "run", corrupt)
    with pytest.raises(HTTPException) as error:
        demo_media_service.normalize_audio(b"corrupto")
    assert error.value.status_code == 422


@pytest.mark.skipif(not REAL_FFMPEG, reason="FFmpeg se verifica también en la imagen Docker")
def test_ffmpeg_real_con_audio_sintetico():
    """CA-338: convierte WAV real y rechaza más de 60 s, sin voz ni llamadas a API."""

    def wav(seconds):
        out = io.BytesIO()
        with wave.open(out, "wb") as stream:
            stream.setparams((1, 2, 8000, 0, "NONE", "not compressed"))
            stream.writeframes(b"\x00\x00" * (8000 * seconds))
        return out.getvalue()

    encoded, seconds = demo_media_service.normalize_audio(wav(1))
    assert seconds == 1
    with wave.open(io.BytesIO(encoded)) as stream:
        assert stream.getframerate() == 16000 and stream.getnchannels() == 1
    with pytest.raises(HTTPException):
        demo_media_service.normalize_audio(wav(61))
    with pytest.raises(HTTPException):
        demo_media_service.normalize_audio(b"archivo corrupto")


def test_ui_grabacion_adjuntos_y_csp():
    """CA-340: micrófono explícito, previsualización local y CSP que permite blob sin recursos remotos."""
    web = start()
    page = web.get("/demo/chat")
    assert "Adjuntar imagen" in page.text and "Adjuntar audio" in page.text and "Grabar audio" in page.text
    assert 'id="attachment-preview"' in page.text
    assert "media-src 'self' blob:" in page.headers["Content-Security-Policy"]
    js = web.get("/demo/assets/demo.js").text
    assert "getUserMedia" in js and "MediaRecorder" in js
    assert "revokeObjectURL" in js and "track.stop()" in js
    assert "innerHTML" not in js


@pytest.mark.skipif(not REAL_FFMPEG, reason="Formatos reales verificados en Docker")
@pytest.mark.parametrize(
    "extension,mime",
    [
        ("ogg", "audio/ogg"),
        ("mp3", "audio/mpeg"),
        ("m4a", "audio/mp4"),
        ("webm", "audio/webm"),
    ],
)
def test_ffmpeg_formatos_reales_y_m4a_con_indice_al_final(tmp_path, extension, mime):
    """CA-338: notas sintéticas en formatos reales, incluyendo M4A que requiere seek, sin voz privada."""
    path = tmp_path / ("prueba." + extension)
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            "anoisesrc=d=10:r=16000",
            "-y",
            str(path),
        ],
        check=True,
        timeout=15,
        capture_output=True,
    )
    normalized, seconds = demo_media_service.normalize_audio(path.read_bytes(), mime)
    assert 9.9 <= seconds <= 10.2
    assert normalized.startswith(b"RIFF")


def test_fallo_inesperado_se_cachea_y_no_repite_lectura(monkeypatch):
    """CA-339: si falla el turno tras una lectura paga, reintentar no vuelve a ejecutarla."""
    from internal.services import conversation_service

    web = start()
    calls = []

    def fail(message):
        calls.append(message)
        assert uploaded_media(UPLOAD_REFERENCE) is not None
        raise RuntimeError("error del proveedor con detalles que no deben salir")

    monkeypatch.setattr(conversation_service, "handle_message", fail)
    data = payload()
    first = upload(web, data)
    second = upload(web, data)
    assert first.status_code == second.status_code == 200
    assert first.json()["reply"] == second.json()["reply"]
    assert "detalles" not in first.text
    assert len(calls) == 1
    assert web.get("/demo/api/traces").json()["traces"][0]["media"]["status"] == "error"
