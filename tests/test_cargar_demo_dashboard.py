"""Tests del generador de base demo para el Dashboard (internal/cargar_demo_dashboard.py)."""

from decimal import Decimal

import pytest
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from sqlalchemy import select

from internal import cargar_demo_dashboard
from internal.agent import norma_agent
from internal.config import get_settings
from internal.database.connection import SessionLocal
from internal.database.models import OrderRecord
from internal.schemas.order_schema import Channel, OrderDraft, OrderItem
from internal.services import dashboard_service, order_service


class _FakeToolChatModel(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self


@pytest.fixture(autouse=True)
def isolated_env(monkeypatch, tmp_path):
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("CHECKPOINT_DB", str(tmp_path / "checkpoints.db"))
    monkeypatch.setenv("ORDERS_FILE", str(tmp_path / "pedidos.csv"))
    monkeypatch.setenv("CATALOG_FILE", "data_example/catalogo_test.csv")
    monkeypatch.delenv("CATALOG_SHEET_ID", raising=False)
    monkeypatch.delenv("ORDERS_SHEET_ID", raising=False)
    get_settings.cache_clear()
    monkeypatch.setattr(norma_agent, "get_chat_model", lambda: _FakeToolChatModel(messages=iter([])))
    norma_agent.get_agent.cache_clear()
    yield
    norma_agent.get_agent.cache_clear()
    get_settings.cache_clear()


def test_cargar_demo_pobla_ordenes_multianio_y_permite_pedidos_en_vivo():
    res = cargar_demo_dashboard.cargar_demo(ordenes=60, semilla=42, limpiar=True)
    assert res["ordenes"] == 60
    assert len(res["conversaciones_demo"]) == 4

    with SessionLocal() as session:
        orders = session.scalars(select(OrderRecord).order_by(OrderRecord.id)).all()
        assert len(orders) == 60
        assert all(o.sheets_synced is True for o in orders)
        assert orders[0].order_id == "ORD-0001"
        assert orders[-1].order_id == "ORD-0060"
        years = {o.created_at.year for o in orders}
        assert 2024 in years

    # El Dashboard lee resumen, métricas anuales y conversaciones sin errores
    summary = dashboard_service.get_summary(period="today")
    assert summary.orders_today >= 1

    metrics = dashboard_service.get_metrics(granularity="year", breakdown_by="brand", period="all")
    assert len(metrics.time_series) >= 2
    assert len(metrics.top_products) >= 1

    convs = dashboard_service.get_conversations()
    assert len(convs) == 4
    detail = dashboard_service.get_conversation_detail(res["conversaciones_demo"][0])
    assert len(detail.messages) >= 4

    # Un pedido real en vivo por encima entra como ORD-0061 sin colisión
    live_draft = OrderDraft(
        draft_id="DRF-LIVE-001",
        customer_id="telegram:tester-en-vivo",
        channel=Channel.TELEGRAM,
        items=[
            OrderItem(
                sku="NOR-SH-KER-900",
                product_name="NORDIKA SHAMPOO KERATINA",
                presentation="X 900 ML",
                quantity=1,
                unit_price=Decimal("12300.00"),
            )
        ],
    )
    live_order = order_service.confirm_draft(live_draft)
    assert live_order.order_id == "ORD-0061"


def test_cargar_demo_rechaza_produccion(monkeypatch):
    monkeypatch.setenv("APP_ENV", "production")
    get_settings.cache_clear()
    with pytest.raises(RuntimeError, match="production"):
        cargar_demo_dashboard.cargar_demo(ordenes=10, limpiar=False)
