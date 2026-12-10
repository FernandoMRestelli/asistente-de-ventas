"""CA-320 a CA-324: sandboxes reales con archivos temporales, sin llamadas a proveedores."""

import threading
from concurrent.futures import ThreadPoolExecutor

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from sqlalchemy import func, select

from internal.agent import norma_agent
from internal.config import get_settings
from internal.database.connection import SessionLocal
from internal.database.models import OrderRecord
from internal.demo_context import current_demo
from internal.main import app
from internal.schemas.order_schema import Channel, OrderDraft, OrderItem
from internal.services import inventory_service, order_service, sheets_service
from internal.services.demo_session_service import COOKIE, DemoSessions

ORIGIN = {"Origin": "https://demo.test", "Content-Type": "application/json"}


@pytest.fixture(autouse=True)
def isolated_demo(monkeypatch, tmp_path):
    monkeypatch.setenv("PUBLIC_DEMO_ENABLED", "true")
    monkeypatch.setenv("PUBLIC_DEMO_DIR", str(tmp_path / "sandboxes"))
    monkeypatch.setenv("PUBLIC_DEMO_DAILY_TURNS", "2")
    monkeypatch.setenv("PUBLIC_DEMO_MAX_TURNS", "2")
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def client():
    return TestClient(app, base_url="https://demo.test")


def confirm():
    """Ejercita el servicio real de registro y la escritura de CSV en el sandbox."""
    scope = current_demo.get()
    product = next(p for p in inventory_service.get_catalog() if p.stock >= 2)
    return order_service.confirm_draft(
        OrderDraft(
            draft_id="prueba-confirmada",
            customer_id=scope.customer_id,
            channel=Channel.WEB,
            items=[OrderItem(sku=product.sku, product_name=product.name, quantity=2, unit_price=product.price)],
        )
    )


def test_dos_visitantes_y_base_operativa_aislados():
    """CA-320: los ejemplos se repiten, los pedidos propios y las reservas no se cruzan."""
    sessions = DemoSessions()
    a, _ = sessions.create()
    b, _ = sessions.create()
    with SessionLocal() as db:
        original = db.scalar(select(func.count()).select_from(OrderRecord))
    before = sessions.run(b, lambda: [(p.sku, p.stock) for p in inventory_service.get_catalog()])
    order = sessions.run(a, confirm)
    assert order.order_id == "ORD-0021"
    assert len(sessions.run(a, sessions.dashboard)["orders"]) == 21
    second = sessions.run(b, sessions.dashboard)
    assert len(second["orders"]) == 20
    assert not any(o["own"] for o in second["orders"])
    assert sessions.run(b, lambda: [(p.sku, p.stock) for p in inventory_service.get_catalog()]) == before
    assert sessions.run(a, lambda: len(sheets_service.get_orders())) == 1
    assert sessions.run(b, lambda: len(sheets_service.get_orders())) == 0
    with SessionLocal() as db:
        assert db.scalar(select(func.count()).select_from(OrderRecord)) == original


def test_end_borra_archivos_revoca_cookie_y_no_recrea():
    """CA-321: terminar elimina también el CSV; repetir end es idempotente."""
    web = client()
    assert web.post("/demo/api/session", headers=ORIGIN, json={}).status_code == 200
    raw = web.cookies.get(COOKIE)
    sessions = DemoSessions()
    sessions.run(raw, confirm)
    folder = sessions.root / sessions.identifier(raw)
    assert (folder / "pedidos.csv").exists()
    assert web.post("/demo/api/end", headers=ORIGIN, json={}).status_code == 200
    assert not folder.exists()
    assert web.cookies.get(COOKIE) is None
    web.cookies.set(COOKIE, raw)
    assert web.get("/demo/api/dashboard").status_code == 410
    assert web.post("/demo/api/end", headers=ORIGIN, json={}).status_code == 200


@pytest.mark.parametrize("column,age", [("seen", 1801), ("created", 7201)])
def test_vencimiento_y_limpieza_tras_reinicio(column, age):
    """CA-322: tanto inactividad como plazo absoluto borran datos con un servicio nuevo."""
    sessions = DemoSessions()
    raw, _ = sessions.create()
    sid = sessions.identifier(raw)
    with sessions.registry() as db:
        db.execute(f"UPDATE sessions SET {column} = {column} - ? WHERE id = ?", (age, sid))
    DemoSessions().prune()
    assert not (sessions.root / sid).exists()
    with pytest.raises(HTTPException) as expired:
        sessions.run(raw, sessions.info)
    assert expired.value.status_code == 410


def test_origen_cookie_secure_y_gestion_protegida(monkeypatch):
    """CA-323: no se puede crear desde otro origen ni usar cookie inventada o el API de operador."""
    web = client()
    assert web.post("/demo/api/session", json={}).status_code == 403
    bad = {**ORIGIN, "Origin": "https://otra.test"}
    assert web.post("/demo/api/session", headers=bad, json={}).status_code == 403
    response = web.post("/demo/api/session", headers=ORIGIN, json={})
    cookie = response.headers["set-cookie"]
    assert all(value in cookie.lower() for value in ("httponly", "secure", "samesite=strict", "path=/demo"))
    assert web.get("/dashboard/orders").status_code == 401
    assert web.post("/dashboard/dev/reset", headers=ORIGIN, json={}).status_code == 401
    assert "no-store" in web.get("/demo/api/dashboard").headers["cache-control"]
    web.cookies.set(COOKIE, "x" * 43)
    assert web.get("/demo/api/dashboard").status_code == 410
    monkeypatch.setenv("PUBLIC_DEMO_ENABLED", "false")
    get_settings.cache_clear()
    assert web.post("/demo/api/session", headers=ORIGIN, json={}).status_code == 404


def test_contextos_concurrentes_y_configuracion_sin_integraciones(monkeypatch):
    """CA-324: configuración, conexión y checkpointer se resuelven por contexto, incluso en paralelo."""
    monkeypatch.setenv("CATALOG_SHEET_ID", "privado-no-consultar")
    monkeypatch.setenv("ORDERS_SHEET_ID", "privado-no-escribir")
    monkeypatch.setenv("OPERATOR_TELEGRAM_CHAT_ID", "123")
    monkeypatch.setenv("MLFLOW_ENABLED", "true")
    monkeypatch.setattr(norma_agent, "get_chat_model", lambda: GenericFakeChatModel(messages=iter([])))
    get_settings.cache_clear()
    sessions = DemoSessions()
    a, _ = sessions.create()
    b, _ = sessions.create()
    barrier = threading.Barrier(2)

    def inspect():
        barrier.wait(timeout=10)
        settings = get_settings()
        assert settings.orders_sheet_id is None and settings.catalog_sheet_id is None
        assert not settings.mlflow_enabled and not settings.operator_telegram_chat_id
        assert not settings.telegram_bot_token and not settings.google_credentials_file
        agent = norma_agent.get_agent()
        assert agent is norma_agent.get_agent()
        conn = agent.graph.checkpointer.conn
        conn.execute("CREATE TABLE IF NOT EXISTS isolation_probe (label TEXT)")
        conn.execute("INSERT INTO isolation_probe VALUES (?)", (settings.database_url,))
        conn.commit()
        assert conn.execute("SELECT COUNT(*) FROM isolation_probe").fetchone()[0] == 1
        return settings.database_url

    with ThreadPoolExecutor(max_workers=2) as pool:
        first = pool.submit(sessions.run, a, inspect)
        second = pool.submit(sessions.run, b, inspect)
        assert first.result() != second.result()
    assert current_demo.get() is None
    assert get_settings().catalog_sheet_id == "privado-no-consultar"


def test_cupo_global_no_se_reinicia_con_nueva_sesion():
    """CA-324: terminar una prueba no devuelve el cupo diario ni lo borra un reinicio."""
    sessions = DemoSessions()
    a, _ = sessions.create()
    sessions.run(a, lambda: None, turn=True)
    sessions.run(a, lambda: None, turn=True)
    sessions.end(a)
    restarted = DemoSessions()
    b, _ = restarted.create()
    with pytest.raises(HTTPException) as limit:
        restarted.run(b, lambda: None, turn=True)
    assert limit.value.status_code == 429


def test_limpieza_no_borra_operacion_en_curso():
    """CA-322/CA-324: el lease impide que el barrido borre una SQLite en uso."""
    sessions = DemoSessions()
    raw, _ = sessions.create()
    sid = sessions.identifier(raw)
    with sessions.registry() as db:
        db.execute("UPDATE sessions SET seen = seen - 1801 WHERE id = ?", (sid,))
    with sessions.lease(sid):
        sessions.prune()
        assert (sessions.root / sid).is_dir()
    sessions.prune()
    assert not (sessions.root / sid).exists()


def test_proxy_https_y_origen_malformado(monkeypatch):
    """CA-323: detrás de un proxy HTTP se valida el origen HTTPS y la cookie sigue siendo Secure."""
    monkeypatch.setenv("PUBLIC_DEMO_ORIGIN", "https://demo.test")
    get_settings.cache_clear()
    proxy = TestClient(app, base_url="http://internal-proxy.test")
    response = proxy.post("/demo/api/session", headers=ORIGIN, json={})
    assert response.status_code == 200
    assert "Secure" in response.headers["set-cookie"]
    assert proxy.post("/demo/api/session", headers={**ORIGIN, "Origin": "https://["}, json={}).status_code == 403


def test_limite_de_sesiones(monkeypatch):
    """CA-324: el cupo de sesiones se libera al terminar, sin restaurar el de turnos."""
    monkeypatch.setenv("PUBLIC_DEMO_MAX_SESSIONS", "1")
    get_settings.cache_clear()
    sessions = DemoSessions()
    first, _ = sessions.create()
    with pytest.raises(HTTPException) as limit:
        sessions.create()
    assert limit.value.status_code == 429
    sessions.end(first)
    assert sessions.create()[0] != first
