"""Trazas personales, sin consultas al servidor MLflow ni llamadas pagas."""

import json
from uuid import uuid4

import pytest

from internal.agent import norma_agent
from internal.config import get_settings
from internal.services import sheets_service
from internal.services.demo_session_service import COOKIE, DemoSessions
from tests.test_agent_graph import ModeloGuionado, _ai, _call, _propuesta
from tests.test_demo_web_chat import HEADERS, send, start


@pytest.fixture(autouse=True)
def demo(monkeypatch, tmp_path):
    monkeypatch.setenv("PUBLIC_DEMO_ENABLED", "true")
    monkeypatch.setenv("PUBLIC_DEMO_DIR", str(tmp_path / "traces"))
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def test_trazas_propias_sin_duplicados_y_borrado():
    """CA-331: dos cookies no comparten trazas, y un reintento resuelto no duplica el turno."""
    a, b = start(), start()
    request_id = str(uuid4())
    assert send(a, "Contame un chiste", request_id).status_code == 200
    assert send(a, "Contame un chiste", request_id).status_code == 200
    traces = a.get("/demo/api/traces").json()["traces"]
    assert len(traces) == 1
    assert traces[0]["llm_calls"] == 0
    assert traces[0]["input_tokens"] == traces[0]["output_tokens"] == 0
    assert "Contame" not in json.dumps(traces)
    assert b.get("/demo/api/traces?session=" + a.cookies.get(COOKIE)).json()["traces"] == []
    raw = a.cookies.get(COOKIE)
    sessions = DemoSessions()
    folder = sessions.root / sessions.identifier(raw)
    assert a.post("/demo/api/end", headers=HEADERS, json={}).status_code == 200
    assert not folder.exists()
    a.cookies.set(COOKIE, raw)
    assert a.get("/demo/api/traces").status_code == 410


@pytest.mark.parametrize("reports", [True, False])
def test_tokens_reportados_o_desconocidos_y_confirmacion_sin_llm(monkeypatch, reports):
    """CA-332: el resumen real cuenta usage_metadata; un uso ausente nunca se disfraza de cero."""
    web = start()
    sessions = DemoSessions()
    sku = sessions.run(
        web.cookies.get(COOKIE), lambda: next(p.sku for p in sheets_service.get_catalog() if p.stock > 3)
    )
    messages = [
        _ai(_call("leer_skill", nombre="tomar_pedido"), _call("search_products", query=sku)),
        _ai(_propuesta("¿Confirmás estas dos unidades?", sku, 2)),
    ]
    if reports:
        for message in messages:
            message.usage_metadata = {"input_tokens": 11, "output_tokens": 7, "total_tokens": 18}
    model = ModeloGuionado(*messages)
    monkeypatch.setattr(norma_agent, "get_chat_model", lambda: model)
    assert send(web, f"Quiero 2 de {sku}").status_code == 200
    trace = web.get("/demo/api/traces").json()["traces"][0]
    assert trace["llm_calls"] == 2
    assert trace["input_tokens"] == (22 if reports else None)
    assert trace["output_tokens"] == (14 if reports else None)
    assert trace["usage_complete"] is reports
    assert "search_products" in trace["tools"]
    assert "respond_to_customer" in trace["tools"]
    assert sku not in json.dumps(trace)
    assert send(web, "confirmar").status_code == 200
    final = web.get("/demo/api/traces").json()["traces"][-1]
    assert final["llm_calls"] == final["input_tokens"] == final["output_tokens"] == 0
    assert final["via"] == "confirmar_directo"


def test_cuarto_acceso_y_navegacion_privada():
    """CA-333: Seguimiento MLFlow va a la vista del visitante, no al panel global o a un iframe."""
    web = start()
    for path in ("/demo", "/demo/chat", "/demo/dashboard", "/demo/traces"):
        response = web.get(path)
        assert response.status_code == 200
        assert "Seguimiento MLFlow" in " ".join(response.text.split())
        assert 'href="/demo/traces"' in response.text
        assert "<iframe" not in response.text
    page = web.get("/demo/traces").text
    assert "no abre el MLflow compartido" in " ".join(page.split())
    js = web.get("/demo/assets/demo.js").text
    assert "No informado" in js and "innerHTML" not in js
