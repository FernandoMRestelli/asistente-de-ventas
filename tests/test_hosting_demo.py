"""Tests para soporte de demo remota en Render con usuario/contraseña (RF-184 a RF-186, CA-314 a CA-317)."""

import base64

import pytest
from fastapi.testclient import TestClient
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from sqlalchemy import delete, select

from internal.agent import norma_agent
from internal.config import get_settings
from internal.database.connection import SessionLocal, init_db
from internal.database.models import ConversationRecord, DraftRecord, OrderRecord
from internal.main import app, maybe_auto_seed_demo

client = TestClient(app)


class _FakeToolChatModel(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self


def _basic_header(user: str, password: str) -> dict[str, str]:
    token = base64.b64encode(f"{user}:{password}".encode()).decode("ascii")
    return {"Authorization": f"Basic {token}"}


@pytest.fixture(autouse=True)
def clean_env(monkeypatch, tmp_path):
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("OPERATOR_TOKEN", "op-secret-test")
    monkeypatch.setenv("CHECKPOINT_DB", str(tmp_path / "checkpoints.db"))
    monkeypatch.setenv("ORDERS_FILE", str(tmp_path / "pedidos.csv"))
    monkeypatch.setenv("CATALOG_FILE", "data_example/catalogo_test.csv")
    for var in (
        "DEMO_AUTH_USER",
        "DEMO_AUTH_PASSWORD",
        "DEMO_AUTO_SEED",
        "DEMO_DISABLE_RESET",
        "DEMO_TELEGRAM_BOT_USERNAME",
        "DEMO_MLFLOW_PUBLIC_URL",
        "CATALOG_SHEET_ID",
        "ORDERS_SHEET_ID",
    ):
        monkeypatch.delenv(var, raising=False)
    get_settings.cache_clear()
    init_db()
    with SessionLocal() as session:
        session.execute(delete(OrderRecord))
        session.execute(delete(DraftRecord))
        session.execute(delete(ConversationRecord))
        session.commit()
    monkeypatch.setattr(norma_agent, "get_chat_model", lambda: _FakeToolChatModel(messages=iter([])))
    norma_agent.get_agent.cache_clear()
    yield
    with SessionLocal() as session:
        session.execute(delete(OrderRecord))
        session.execute(delete(DraftRecord))
        session.execute(delete(ConversationRecord))
        session.commit()
    norma_agent.get_agent.cache_clear()
    get_settings.cache_clear()


def test_basic_auth_protege_dashboard_y_permite_health(monkeypatch):
    """CA-314: Basic Auth protege UI y API demo con WWW-Authenticate y deja /health abierto (RF-184)."""
    monkeypatch.setenv("DEMO_AUTH_USER", "docente")
    monkeypatch.setenv("DEMO_AUTH_PASSWORD", "clave-demo-123")
    get_settings.cache_clear()

    # /health siempre abierto para healthcheck del PaaS
    assert client.get("/health").status_code == 200

    # Sin credenciales -> 401 con WWW-Authenticate: Basic
    r_ui_no_auth = client.get("/dashboard/ui")
    assert r_ui_no_auth.status_code == 401
    assert "Basic" in r_ui_no_auth.headers.get("www-authenticate", "")

    r_api_bad = client.get("/dashboard/summary", headers=_basic_header("docente", "mal"))
    assert r_api_bad.status_code == 401
    assert "Basic" in r_api_bad.headers.get("www-authenticate", "")

    # Credenciales válidas -> 200 en UI y en API
    ok_headers = _basic_header("docente", "clave-demo-123")
    assert client.get("/dashboard/ui", headers=ok_headers).status_code == 200
    assert client.get("/dashboard/summary", headers=ok_headers).status_code == 200


def test_produccion_ignora_basic_auth_y_auto_seed(monkeypatch):
    """CA-315: en APP_ENV=production se ignoran DEMO_AUTH_* y DEMO_AUTO_SEED (RF-184, RF-185)."""
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("DEMO_AUTH_USER", "docente")
    monkeypatch.setenv("DEMO_AUTH_PASSWORD", "clave-demo-123")
    monkeypatch.setenv("DEMO_AUTO_SEED", "true")
    get_settings.cache_clear()

    # Basic Auth no reemplaza OPERATOR_TOKEN en producción
    assert client.get("/dashboard/summary", headers=_basic_header("docente", "clave-demo-123")).status_code == 401
    assert client.get("/dashboard/summary", headers={"X-Operator-Token": "op-secret-test"}).status_code == 200

    # Auto-seed no siembra nada en producción
    assert maybe_auto_seed_demo(ordenes=20, semilla=42) is False
    with SessionLocal() as session:
        assert session.scalars(select(OrderRecord)).all() == []


def test_redirect_raiz_y_auto_seed_idempotente(monkeypatch):
    """CA-316: GET / redirige a /dashboard/ui y DEMO_AUTO_SEED siembra de forma idempotente (RF-185)."""
    r_root = client.get("/", follow_redirects=False)
    assert r_root.status_code in (302, 307)
    assert r_root.headers["location"] == "/dashboard/ui"

    monkeypatch.setenv("DEMO_AUTO_SEED", "true")
    get_settings.cache_clear()

    assert maybe_auto_seed_demo(ordenes=20, semilla=42) is True
    with SessionLocal() as session:
        count_first = len(session.scalars(select(OrderRecord)).all())
    assert count_first == 20

    # Segunda invocación es idempotente y no duplica órdenes
    assert maybe_auto_seed_demo(ordenes=20, semilla=42) is False
    with SessionLocal() as session:
        assert len(session.scalars(select(OrderRecord)).all()) == 20


def test_disable_reset_y_metadata_demo_status(monkeypatch):
    """CA-317: DEMO_DISABLE_RESET bloquea /dev/reset (403) y /demo/status expone bot y MLflow (RF-186)."""
    monkeypatch.setenv("DEMO_DISABLE_RESET", "true")
    monkeypatch.setenv("DEMO_TELEGRAM_BOT_USERNAME", "@norma_demo_tp_bot")
    monkeypatch.setenv("DEMO_MLFLOW_PUBLIC_URL", "https://norma-mlflow.onrender.com")
    get_settings.cache_clear()

    headers = {"X-Operator-Token": "op-secret-test"}
    status_resp = client.get("/dashboard/demo/status", headers=headers)
    assert status_resp.status_code == 200
    data = status_resp.json()
    assert data["reset_enabled"] is False
    assert data["demo_telegram_bot"] == "norma_demo_tp_bot"
    assert data["demo_mlflow_url"] == "https://norma-mlflow.onrender.com"

    reset_resp = client.post("/dashboard/dev/reset", headers=headers, json={"confirm": "BORRAR"})
    assert reset_resp.status_code == 403
