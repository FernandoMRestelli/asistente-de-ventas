"""Dashboard operativo completo dentro de sandboxes: datos sintéticos y cero llamadas al LLM."""

import io
import json
import re

import pytest
from fastapi.testclient import TestClient
from openpyxl import load_workbook
from sqlalchemy import func, select

from internal.config import get_settings
from internal.database.connection import SessionLocal
from internal.database.models import OrderRecord
from internal.demo_context import current_demo
from internal.main import app
from internal.services import google_sheets_client
from internal.services.demo_dashboard_view import resources
from internal.services.demo_session_service import COOKIE, DemoSessions
from tests.test_demo_personal import confirm
from tests.test_demo_web_chat import HEADERS, start

BASE = "/demo/api/operational"


@pytest.fixture(autouse=True)
def demo(monkeypatch, tmp_path):
    monkeypatch.setenv("PUBLIC_DEMO_ENABLED", "true")
    monkeypatch.setenv("PUBLIC_DEMO_DIR", str(tmp_path / "complete"))
    monkeypatch.setenv("CATALOG_SHEET_ID", "catalogo-privado-no-leer")
    monkeypatch.setenv("ORDERS_SHEET_ID", "pedidos-privados-no-escribir")
    monkeypatch.setattr(google_sheets_client, "get_client", lambda: pytest.fail("No usar Sheets en el sandbox"))
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()
    assert current_demo.get() is None


def values(content):
    book = load_workbook(io.BytesIO(content))
    return json.dumps([list(row) for sheet in book for row in sheet.values], default=str)


def test_pedidos_kpis_excel_y_detalle_no_cruzan_visitantes():
    """CA-341: ejemplos idénticos, orden/nota solo en A, KPIs y Excel propios; base operativa intacta."""
    a, b = start(), start()
    sessions = DemoSessions()
    with SessionLocal() as db:
        before = db.scalar(select(func.count()).select_from(OrderRecord))
    initial = a.get(BASE + "/metrics").json()
    assert len(a.get(BASE + "/orders").json()) == len(b.get(BASE + "/orders").json()) == 20
    assert len(a.get(BASE + "/stock").json()) > 100

    def create():
        order = confirm()
        with SessionLocal() as db:
            row = db.get(OrderRecord, order.order_id)
            if row is None:
                row = db.scalar(select(OrderRecord).where(OrderRecord.order_id == order.order_id))
            row.notes = "Referencia exclusiva de la prueba A"
            db.commit()
        return order

    order = sessions.run(a.cookies.get(COOKIE), create)
    a_orders = a.get(BASE + "/orders").json()
    assert len(a_orders) == 21 and len(b.get(BASE + "/orders").json()) == 20
    own = next(item for item in a_orders if item["order_id"] == order.order_id)
    assert own["customer_id"] == "Tu pedido"
    assert own["notes"] == "Referencia exclusiva de la prueba A"
    assert all(item["customer_id"] == "Cliente de ejemplo" for item in b.get(BASE + "/orders").json())
    assert a.get(BASE + f"/orders/{order.order_id}").status_code == 200
    assert b.get(BASE + f"/orders/{order.order_id}").status_code == 404
    assert a.get(BASE + "/summary").json()["orders_today"] == b.get(BASE + "/summary").json()["orders_today"] + 1
    assert a.get(BASE + "/metrics").json()["total_revenue"] != initial["total_revenue"]
    assert b.get(BASE + "/metrics").json()["total_revenue"] == initial["total_revenue"]
    a_excel, b_excel = a.get(BASE + "/orders/export"), b.get(BASE + "/orders/export")
    assert a_excel.status_code == b_excel.status_code == 200
    assert "Referencia exclusiva de la prueba A" in values(a_excel.content)
    assert "Referencia exclusiva de la prueba A" not in values(b_excel.content)
    assert "Tu pedido" in values(a_excel.content)
    assert sessions.identifier(a.cookies.get(COOKIE)) not in values(a_excel.content)
    assert "no-store" in a_excel.headers["cache-control"]
    with SessionLocal() as db:
        assert db.scalar(select(func.count()).select_from(OrderRecord)) == before


def test_estados_aislados_transiciones_origen_y_rutas_cerradas():
    """CA-342: simular estados solo en A, rechazar transiciones ilegales y administración global."""
    a, b = start(), start()
    path = BASE + "/orders/ORD-0001/status"
    assert a.post(path, headers=HEADERS, json={"status": "Preparado"}).status_code == 200
    assert a.get(BASE + "/orders/ORD-0001").json()["status"] == "Preparado"
    assert b.get(BASE + "/orders/ORD-0001").json()["status"] == "Recibido"
    assert a.post(path, headers=HEADERS, json={"status": "Recibido"}).status_code == 400
    assert a.post(path, headers=HEADERS, json={"status": "Inexistente"}).status_code == 400
    assert (
        a.post(path, headers={**HEADERS, "Origin": "https://ajeno.test"}, json={"status": "Retirado"}).status_code
        == 403
    )
    for suffix in ("/dev/reset", "/demo/enable", "/demo/disable", "/conversations/1/resolve"):
        assert a.post(BASE + suffix, headers=HEADERS, json={}).status_code in {404, 405}
    assert a.post(path, headers=HEADERS, json={"status": "Preparado", "customer_id": "ajeno"}).status_code == 422
    assert TestClient(app, base_url="https://demo.test").get(BASE + "/orders").status_code == 410
    assert a.get("/orders/ORD-0001").status_code == 401
    assert a.get("/dashboard/summary").status_code == 401
    assert a.post("/demo/api/end", headers=HEADERS, json={}).status_code == 200
    assert a.get(BASE + "/summary").status_code == 410


@pytest.mark.parametrize(
    "suffix",
    [
        "/summary?period=7d",
        "/orders?limit=5&offset=1",
        "/stock?low=true",
        "/conversations",
        "/metrics?granularity=week&breakdown=brand&period=custom&date_from=2020-01-01&date_to=2030-01-01",
        "/demo/status",
    ],
)
def test_consultas_contratos_y_selector_ajeno_ignorado(suffix):
    """CA-341/CA-344: filtros válidos, datos dentro de la cookie y expiración explícita al cliente."""
    web = start()
    join = "&" if "?" in suffix else "?"
    response = web.get(BASE + suffix + join + "customer_id=otra-persona")
    assert response.status_code == 200, response.text
    assert float(response.headers["X-Demo-Expires-At"]) > 0
    assert web.get(BASE + "/metrics?period=inventado").status_code == 422


def test_plantilla_compartida_csp_y_credencial_no_expuesta():
    """CA-343: plantilla única, assets locales y CSP estricta sin código inline ni token de operador."""
    web = start()
    page = web.get("/demo/dashboard")
    assert page.status_code == 200
    for word in ("Ventas &amp; KPIs", "Catálogo", "Descargar Excel", "Terminar prueba", "Seguimiento MLFlow"):
        assert word in page.text
    assert 'src="https://' not in page.text
    assert not re.search(r"<script>(.*?)</script>", page.text, re.S)
    assert "unsafe-inline" not in page.headers["Content-Security-Policy"]
    assert "unsafe-eval" not in page.headers["Content-Security-Policy"]
    app_js = web.get("/demo/assets/dashboard-app.js").text
    assert "norma_operator_token" not in app_js and "X-Operator-Token" not in app_js
    assert "data-demo-click" in app_js and 'onclick="' not in app_js
    assert "let autoRefreshActive = false" in app_js
    personal_js = web.get("/demo/assets/dashboard-personal.js").text
    assert "credentials" in personal_js and "BroadcastChannel" in personal_js
    assert "setInterval(showPersonalDeadline" in personal_js
    assert "eval(" not in personal_js and "new Function" not in personal_js
    assert web.get("/demo/assets/dashboard-utilities.css").status_code == 200
    assert web.get("/demo/assets/chart-4.4.3.min.js").status_code == 200
    assert web.get("/demo/assets/page").status_code == 404
    assert "tailwind" not in resources()["page"]
    dashboard_css = web.get("/demo/assets/dashboard-style.css").text
    assert ".personal-demo-shell {max-width:1440px;margin:0 auto;padding:28px 32px 0;width:100%;" in dashboard_css
    assert ".personal-dashboard-toolbar {max-width:1440px;width:100%;margin:0 auto;padding:12px 32px;" in dashboard_css
    assert ".personal-demo-integration {max-width:1440px;width:100%;margin:0 auto;padding:20px 32px;" in dashboard_css
