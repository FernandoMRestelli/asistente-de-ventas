"""Chat web del sandbox con modelo guionado: sin red ni llamadas pagas."""

from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from internal.agent import norma_agent
from internal.config import get_settings
from internal.main import app
from internal.schemas.conversation_schema import ChannelReply
from internal.services import conversation_service, sheets_service
from internal.services.demo_session_service import COOKIE, DemoSessions
from tests.test_agent_graph import ModeloGuionado, _ai, _call, _propuesta

HEADERS = {"Origin": "https://demo.test", "Content-Type": "application/json"}


@pytest.fixture(autouse=True)
def demo(monkeypatch, tmp_path):
    monkeypatch.setenv("PUBLIC_DEMO_ENABLED", "true")
    monkeypatch.setenv("PUBLIC_DEMO_DIR", str(tmp_path / "demo"))
    monkeypatch.setenv("PUBLIC_DEMO_MAX_TURNS", "10")
    monkeypatch.setenv("PUBLIC_DEMO_DAILY_TURNS", "10")
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def start():
    web = TestClient(app, base_url="https://demo.test")
    assert web.post("/demo/api/session", headers=HEADERS, json={}).status_code == 200
    return web


def send(web, message, request_id=None):
    return web.post(
        "/demo/api/messages",
        headers=HEADERS,
        json={
            "text": message,
            "request_id": request_id or str(uuid4()),
        },
    )


def test_pedido_modificacion_confirmacion_y_otro_visitante(monkeypatch):
    """CA-325: el grafo real conserva su propuesta entre requests y registra solo al confirmar."""
    first, second = start(), start()
    sessions = DemoSessions()
    sku = sessions.run(
        first.cookies.get(COOKIE), lambda: next(p.sku for p in sheets_service.get_catalog() if p.stock > 3)
    )
    model = ModeloGuionado(
        _ai(_call("leer_skill", nombre="tomar_pedido"), _call("search_products", query=sku)),
        _ai(_propuesta("Te armo dos unidades. ¿Lo confirmás?", sku, 2)),
        _ai(_call("leer_skill", nombre="tomar_pedido"), _call("search_products", query=sku)),
        _ai(_propuesta("Lo cambio a tres unidades. ¿Lo confirmás?", sku, 3)),
    )
    monkeypatch.setattr(norma_agent, "get_chat_model", lambda: model)
    response = send(first, f"Quiero 2 de {sku}")
    assert response.status_code == 200, response.text
    assert "2 x" in response.json()["reply"]
    assert not any(o["own"] for o in first.get("/demo/api/dashboard").json()["orders"])
    response = send(first, "Mejor poneme 3")
    assert response.status_code == 200, response.text
    assert "3 x" in response.json()["reply"]
    assert not any(o["own"] for o in first.get("/demo/api/dashboard").json()["orders"])
    assert send(first, "confirmar").status_code == 200
    orders = first.get("/demo/api/dashboard").json()["orders"]
    own = [o for o in orders if o["own"]]
    assert len(own) == 1
    assert "3 x" in own[0]["items_summary"]
    assert not any(o["own"] for o in second.get("/demo/api/dashboard").json()["orders"])
    assert len(first.get("/demo/api/messages").json()) == 3
    assert second.get("/demo/api/messages").json() == []


def test_reintento_y_validaciones_antes_del_modelo(monkeypatch):
    """CA-326: un UUID no duplica llamadas ni cupo; no admite cliente ajeno, adjuntos o payload grande."""
    calls = []
    monkeypatch.setattr(
        conversation_service,
        "handle_message",
        lambda message: (calls.append(message) or ChannelReply(text="Hola, ¿qué te preparo?")),
    )
    web = start()
    request_id = str(uuid4())
    first = send(web, "hola", request_id)
    repeated = send(web, "hola", request_id)
    assert first.status_code == repeated.status_code == 200
    assert len(calls) == 1
    assert first.json()["session"]["remaining_turns"] == repeated.json()["session"]["remaining_turns"]
    assert send(web, "otro mensaje", request_id).status_code == 409
    assert send(web, "a" * 4001).status_code == 422
    assert send(web, "a" * 17000).status_code == 413
    assert (
        web.post(
            "/demo/api/messages",
            headers=HEADERS,
            json={
                "request_id": str(uuid4()),
                "text": "hola",
                "customer_id": "otra-persona",
            },
        ).status_code
        == 422
    )
    assert (
        web.post(
            "/demo/api/messages",
            headers=HEADERS,
            json={
                "request_id": str(uuid4()),
                "text": "hola",
                "media_url": "https://example.com/image.png",
            },
        ).status_code
        == 422
    )
    assert len(calls) == 1


def test_paginas_estilo_texto_seguro_y_terminacion():
    """CA-327: navegación web, integración explicada y render sin HTML de usuario."""
    web = start()
    for path in ("/demo/chat", "/demo/dashboard"):
        page = web.get(path)
        assert page.status_code == 200
        assert "Asistente de ventas" in page.text
        assert "Terminar prueba" in page.text
        assert "Integrable con WhatsApp, Telegram y otros servicios de mensajería" in " ".join(page.text.split())
        assert "t.me/" not in " ".join(page.text.split())
    js = web.get("/demo/assets/demo.js").text
    assert "textContent" in js and "innerHTML" not in js
    assert "beforeunload" not in js
    assert web.get("/demo/assets/no-existe.js").status_code == 404
    assert web.post("/demo/api/end", headers=HEADERS, json={}).status_code == 200
    assert web.get("/demo/api/messages").status_code == 410
