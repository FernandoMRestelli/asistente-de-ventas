"""Tests para descarga Excel en Dashboard, Modo Demo no destructivo y Reset de pruebas (RF-181 a RF-183)."""

import csv
import io
from decimal import Decimal
from unittest.mock import Mock

import openpyxl
import pytest
from fastapi.testclient import TestClient
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from sqlalchemy import select

from internal.agent import norma_agent
from internal.config import get_settings
from internal.database.connection import SessionLocal
from internal.database.models import ConversationRecord, OrderRecord
from internal.main import app
from internal.schemas.order_schema import Channel, OrderDraft, OrderItem
from internal.services import google_sheets_client, order_service, sheets_service

TOKEN = "token-dev-demo-reset"
HEADERS = {"Authorization": f"Bearer {TOKEN}"}


class _FakeToolChatModel(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self


@pytest.fixture
def env_dev(monkeypatch, tmp_path):
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("OPERATOR_TOKEN", TOKEN)
    monkeypatch.setenv("ORDERS_FILE", str(tmp_path / "pedidos.csv"))
    monkeypatch.setenv("ORDER_LINES_FILE", str(tmp_path / "pedidos_lineas.csv"))
    monkeypatch.setenv("CHECKPOINT_DB", str(tmp_path / "checkpoints.db"))
    monkeypatch.setenv("CATALOG_FILE", "data_example/catalogo_test.csv")
    monkeypatch.delenv("CATALOG_SHEET_ID", raising=False)
    monkeypatch.delenv("ORDERS_SHEET_ID", raising=False)
    monkeypatch.delenv("ORDER_LINES_WORKSHEET", raising=False)
    get_settings.cache_clear()
    monkeypatch.setattr(norma_agent, "get_chat_model", lambda: _FakeToolChatModel(messages=iter([])))
    norma_agent.get_agent.cache_clear()
    yield tmp_path
    norma_agent.get_agent.cache_clear()
    get_settings.cache_clear()


def _crear_orden_real() -> str:
    draft = OrderDraft(
        draft_id="drf-real-1",
        customer_id="telegram:cliente-real-99",
        customer_name="Salón Real",
        channel=Channel.TELEGRAM,
        items=[
            OrderItem(
                sku="NOR-SH-KER-900",
                product_name="NORDIKA SHAMPOO KERATINA X 900 ML",
                quantity=2,
                unit_price=Decimal("12300.00"),
            )
        ],
    )
    order = order_service.confirm_draft(draft)
    return order.order_id


def test_modo_demo_no_destructivo_conserva_ordenes_reales(env_dev):
    """CA-308 / RF-182: activar Modo Demo suma DEMO-* sin pisar ORD-*; desactivar borra solo DEMO-*."""
    client = TestClient(app)
    real_id = _crear_orden_real()
    assert real_id.startswith("ORD-")

    # Antes de activar
    r0 = client.get("/dashboard/demo/status", headers=HEADERS)
    assert r0.status_code == 200
    assert r0.json()["dev_tools_enabled"] is True
    assert r0.json()["demo_active"] is False

    # Activar con 20 órdenes para que el test sea rápido
    r1 = client.post("/dashboard/demo/enable", json={"ordenes": 20, "semilla": 7}, headers=HEADERS)
    assert r1.status_code == 200
    data1 = r1.json()
    assert data1["demo_active"] is True
    assert data1["demo_orders_count"] == 20
    assert data1["demo_conversations_count"] == 4

    with SessionLocal() as session:
        ordenes = list(session.scalars(select(OrderRecord)).all())
        ids = {o.order_id for o in ordenes}
        assert real_id in ids
        demo_ordenes = [o for o in ordenes if o.order_id.startswith("DEMO-")]
        assert len(demo_ordenes) == 20
        assert all(o.sheets_synced for o in demo_ordenes)
        assert all(o.source == "demo" for o in demo_ordenes)

    # Desactivar: borra solo DEMO-* y conserva la orden real
    r2 = client.post("/dashboard/demo/disable", headers=HEADERS)
    assert r2.status_code == 200
    data2 = r2.json()
    assert data2["demo_active"] is False
    assert data2["demo_orders_count"] == 0
    assert data2["demo_conversations_count"] == 0

    with SessionLocal() as session:
        restantes = list(session.scalars(select(OrderRecord)).all())
        assert [o.order_id for o in restantes] == [real_id]


def test_herramientas_dev_bloqueadas_en_produccion(monkeypatch):
    """CA-309 / RF-182, RF-183: en APP_ENV=production los endpoints devuelven 403 y dev_tools_enabled=False."""
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("OPERATOR_TOKEN", TOKEN)
    get_settings.cache_clear()
    client = TestClient(app)

    status_resp = client.get("/dashboard/demo/status", headers=HEADERS)
    assert status_resp.status_code == 200
    assert status_resp.json()["dev_tools_enabled"] is False

    assert client.post("/dashboard/demo/enable", headers=HEADERS).status_code == 403
    assert client.post("/dashboard/demo/disable", headers=HEADERS).status_code == 403
    assert client.post("/dashboard/dev/reset", json={"confirm": "BORRAR"}, headers=HEADERS).status_code == 403
    get_settings.cache_clear()


def test_reset_exige_confirmacion_borrar(env_dev):
    """CA-310 / RF-183: sin confirm='BORRAR' exacto devuelve 422 y conserva los datos."""
    client = TestClient(app)
    real_id = _crear_orden_real()

    r = client.post("/dashboard/dev/reset", json={"confirm": "borrar"}, headers=HEADERS)
    assert r.status_code == 422

    with SessionLocal() as session:
        assert session.scalar(select(OrderRecord).where(OrderRecord.order_id == real_id)) is not None


def test_reset_limpia_sqlite_csv_y_sheet2_conservando_encabezados(env_dev, monkeypatch):
    """CA-311 / RF-183: reset en development vacía SQLite, CSV locales y Google Sheet 2 conservando fila 1."""
    monkeypatch.setenv("ORDERS_SHEET_ID", "sheet-demo-id")
    monkeypatch.setenv("ORDER_LINES_WORKSHEET", "Lineas")
    get_settings.cache_clear()

    fake_sheets = Mock()
    fake_sheets.clear_data_rows.side_effect = [3, 7]
    monkeypatch.setattr(sheets_service, "orders_to_sheet", lambda: True)
    monkeypatch.setattr(google_sheets_client, "get_client", lambda: fake_sheets)

    # Escribir CSVs con encabezados + filas de prueba
    orders_csv = env_dev / "pedidos.csv"
    lines_csv = env_dev / "pedidos_lineas.csv"
    with open(orders_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(sheets_service.ORDER_COLUMNS)
        w.writerow(["ORD-0001"] + [""] * (len(sheets_service.ORDER_COLUMNS) - 1))
    with open(lines_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(sheets_service.LINE_COLUMNS)
        w.writerow(["ORD-0001"] + [""] * (len(sheets_service.LINE_COLUMNS) - 1))

    client = TestClient(app)
    client.post("/dashboard/demo/enable", json={"ordenes": 12, "semilla": 1}, headers=HEADERS)

    resp = client.post("/dashboard/dev/reset", json={"confirm": "BORRAR"}, headers=HEADERS)
    assert resp.status_code == 200
    body = resp.json()
    assert body["orders_deleted"] >= 12
    assert body["conversations_deleted"] >= 4
    assert body["csv_orders_removed"] == 1
    assert body["csv_lines_removed"] == 1
    assert body["sheet_orders_removed"] == 3
    assert body["sheet_lines_removed"] == 7

    with SessionLocal() as session:
        assert list(session.scalars(select(OrderRecord)).all()) == []
        assert list(session.scalars(select(ConversationRecord)).all()) == []

    # CSVs conservan exactamente la fila 1 de encabezados
    with open(orders_csv, "r", encoding="utf-8", newline="") as f:
        rows_o = list(csv.reader(f))
    assert rows_o == [list(sheets_service.ORDER_COLUMNS)]
    with open(lines_csv, "r", encoding="utf-8", newline="") as f:
        rows_l = list(csv.reader(f))
    assert rows_l == [list(sheets_service.LINE_COLUMNS)]

    assert fake_sheets.clear_data_rows.call_count == 2


def test_dashboard_ui_expone_export_demo_y_reset():
    """CA-312 / RF-181, RF-182, RF-183: la UI incluye botón Excel, Modo Demo y Reset."""
    client = TestClient(app)
    resp = client.get("/dashboard/ui")
    assert resp.status_code == 200
    html = resp.text
    assert "btnExportOrdersExcel" in html
    assert "/orders/export" in html
    assert "btnToggleDemo" in html
    assert "/dashboard/demo/enable" in html
    assert "btnOpenDevReset" in html
    assert "/dashboard/dev/reset" in html


def test_export_excel_funciona_tras_reset(env_dev):
    """CA-313 / RF-181, RF-183: GET /orders/export devuelve un .xlsx válido tras resetear la base."""
    client = TestClient(app)
    assert client.post("/dashboard/dev/reset", json={"confirm": "BORRAR"}, headers=HEADERS).status_code == 200

    resp = client.get("/orders/export", headers=HEADERS)
    assert resp.status_code == 200
    wb = openpyxl.load_workbook(io.BytesIO(resp.content))
    assert "Órdenes" in wb.sheetnames
    assert "Líneas" in wb.sheetnames


def test_reset_funciona_si_checkpoints_db_esta_abierto_por_otro_proceso(env_dev, monkeypatch):
    """CA-311 / RF-183: si checkpoints.db da PermissionError al borrar (bot corriendo en Windows), limpia vía SQL."""
    import sqlite3
    from pathlib import Path

    cp_path = env_dev / "checkpoints.db"
    with sqlite3.connect(str(cp_path)) as conn:
        conn.execute("CREATE TABLE checkpoints (thread_id TEXT)")
        conn.execute("INSERT INTO checkpoints VALUES ('1')")
        conn.commit()

    orig_unlink = Path.unlink

    def fake_unlink(self, *args, **kwargs):
        if self.name.startswith("checkpoints.db"):
            raise PermissionError("archivo en uso por otro proceso")
        return orig_unlink(self, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", fake_unlink)

    client = TestClient(app)
    resp = client.post("/dashboard/dev/reset", json={"confirm": "BORRAR"}, headers=HEADERS)
    assert resp.status_code == 200

    with sqlite3.connect(str(cp_path)) as conn:
        assert conn.execute("SELECT COUNT(*) FROM checkpoints").fetchone()[0] == 0
