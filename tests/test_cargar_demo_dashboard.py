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
    """CA-300: siembra órdenes 2024-hoy con sheets_synced=True y permite pedidos en vivo encima (RF-177)."""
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
    """CA-301: cargar_demo rechaza ejecutarse si APP_ENV=production (RF-177)."""
    monkeypatch.setenv("APP_ENV", "production")
    get_settings.cache_clear()
    with pytest.raises(RuntimeError, match="production"):
        cargar_demo_dashboard.cargar_demo(ordenes=10, limpiar=False)


def test_limpiar_pide_confirmacion_salvo_con_flag_si(monkeypatch):
    """CA-302: --limpiar sin --si pide confirmación interactiva y no borra si el usuario cancela (RF-177)."""
    cargar_demo_dashboard.cargar_demo(ordenes=12, semilla=7, limpiar=True)

    monkeypatch.setattr("builtins.input", lambda _prompt: "n")
    rc_cancel = cargar_demo_dashboard.main(["--limpiar", "--ordenes", "15"])
    assert rc_cancel == 1
    with SessionLocal() as session:
        assert len(session.scalars(select(OrderRecord)).all()) == 12

    rc_force = cargar_demo_dashboard.main(["--limpiar", "--si", "--ordenes", "15", "--semilla", "7"])
    assert rc_force == 0
    with SessionLocal() as session:
        assert len(session.scalars(select(OrderRecord)).all()) == 15


def test_cargar_demo_usa_solo_canales_del_mvp():
    """CA-303: el seeder usa únicamente canales del MVP (telegram y web), sin whatsapp (D-53, RF-177)."""
    cargar_demo_dashboard.cargar_demo(ordenes=30, semilla=42, limpiar=True)
    with SessionLocal() as session:
        canales = {o.channel for o in session.scalars(select(OrderRecord)).all()}
    assert canales <= {"telegram", "web"}
    assert "whatsapp" not in canales
