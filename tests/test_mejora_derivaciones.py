"""Tests para mejoras de derivaciones a atención humana y Dashboard (RF-170 a RF-176, CA-290 a CA-299)."""

from datetime import UTC, datetime, timedelta
from decimal import Decimal
from types import SimpleNamespace

import pytest
from fastapi import HTTPException
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import HumanMessage
from sqlalchemy import delete, select

from internal import verificar_claves
from internal.agent import norma_agent
from internal.config import get_settings
from internal.database.connection import SessionLocal, init_db
from internal.database.models import ConversationRecord, DraftRecord, OrderRecord
from internal.schemas.agent_schema import AgentOutcome
from internal.schemas.catalog_schema import Product
from internal.schemas.dashboard_schema import ConversationResolveRequest, DraftItemInput
from internal.schemas.order_schema import Channel, DraftStatus, IncomingMessage, MessageType
from internal.services import (
    conversation_service,
    dashboard_service,
    inventory_service,
    message_service,
    telegram_service,
)


class _FakeToolChatModel(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self


CATALOGO_TEST = [
    Product(
        sku="SKU-SH-900",
        name="SHAMPOO KERATINA",
        brand="NORDIKA",
        presentation="X 900 ML",
        category="SHAMPOO",
        price=Decimal("10000.00"),
        stock=10,
        min_stock=2,
    ),
    Product(
        sku="SKU-AC-900",
        name="ACONDICIONADOR KERATINA",
        brand="NORDIKA",
        presentation="X 900 ML",
        category="ACONDICIONADOR",
        price=Decimal("8000.00"),
        stock=5,
        min_stock=2,
    ),
]


@pytest.fixture(autouse=True)
def clean_state(monkeypatch, tmp_path):
    monkeypatch.setenv("CHECKPOINT_DB", str(tmp_path / "checkpoints.db"))
    monkeypatch.delenv("OPERATOR_TELEGRAM_CHAT_ID", raising=False)
    monkeypatch.delenv("DASHBOARD_PUBLIC_URL", raising=False)
    get_settings.cache_clear()
    init_db()
    with SessionLocal() as session:
        session.execute(delete(OrderRecord))
        session.execute(delete(DraftRecord))
        session.execute(delete(ConversationRecord))
        session.commit()
    monkeypatch.setattr(norma_agent, "get_chat_model", lambda: _FakeToolChatModel(messages=iter([])))
    norma_agent.get_agent.cache_clear()
    monkeypatch.setattr(inventory_service, "get_catalog", lambda: list(CATALOGO_TEST))
    yield
    with SessionLocal() as session:
        session.execute(delete(OrderRecord))
        session.execute(delete(DraftRecord))
        session.execute(delete(ConversationRecord))
        session.commit()
    norma_agent.get_agent.cache_clear()
    get_settings.cache_clear()


class _FakeTelegram:
    def __init__(self, fail: bool = False):
        self.sent: list[tuple[int, str]] = []
        self.fail = fail

    def send_message(self, chat_id: int, text: str) -> None:
        if self.fail:
            raise RuntimeError("Telegram down")
        self.sent.append((chat_id, text))

    def get_me(self) -> dict:
        return {"username": "norma_test_bot"}


def test_alerta_derivacion_sin_pii_y_resiliente(monkeypatch):
    """CA-290: alerta sin PII con id, canal, motivo y link; fallo de Telegram no corta el turno."""
    monkeypatch.setenv("OPERATOR_TELEGRAM_CHAT_ID", "-100999888")
    monkeypatch.setenv("DASHBOARD_PUBLIC_URL", "https://norma.example/dashboard/ui")
    get_settings.cache_clear()

    tg = _FakeTelegram()
    monkeypatch.setattr(telegram_service, "get_client", lambda: tg)

    class _FakeAgent:
        def handle(self, **kwargs):
            return AgentOutcome(
                kind="derivada",
                message="Te paso con alguien del equipo.",
                cerrada=True,
                derivation_reason="condicion_comercial",
            )

    monkeypatch.setattr(conversation_service, "get_agent", lambda: _FakeAgent())

    reply = conversation_service.handle_message(
        IncomingMessage(
            customer_id="telegram:555123456",
            customer_name="Juan Perez Secreto",
            channel=Channel.TELEGRAM,
            text="Hola soy Juan clave-privada-xyz quiero descuento por bulto",
        )
    )
    assert "equipo" in reply.text
    assert len(tg.sent) == 1
    chat_id, alert_text = tg.sent[0]
    assert chat_id == -100999888
    assert "condicion_comercial" in alert_text
    assert "telegram" in alert_text
    assert "https://norma.example/dashboard/ui" in alert_text
    # RNF-03 / RNF-14: cero texto del cliente ni PII en la alerta
    assert "Juan" not in alert_text
    assert "clave-privada-xyz" not in alert_text
    assert "555123456" not in alert_text

    # Si Telegram falla en la alerta, el cliente igual recibe su respuesta
    monkeypatch.setattr(telegram_service, "get_client", lambda: _FakeTelegram(fail=True))
    reply2 = conversation_service.handle_message(
        IncomingMessage(
            customer_id="telegram:777888",
            channel=Channel.TELEGRAM,
            text="Quiero hablar con un asesor",
        )
    )
    assert "equipo" in reply2.text


def test_alerta_a_consultar_no_bloqueante_y_sin_ruido_fuera_del_rubro(monkeypatch):
    """CA-291: solo `a_consultar` dispara alerta no bloqueante; `fuera_del_rubro` no alerta."""
    monkeypatch.setenv("OPERATOR_TELEGRAM_CHAT_ID", "-100999888")
    get_settings.cache_clear()
    tg = _FakeTelegram()
    monkeypatch.setattr(telegram_service, "get_client", lambda: tg)

    outcomes = iter(
        [
            AgentOutcome(
                kind="fuera_de_catalogo",
                message="No tengo esa tintura cargada, lo consulto con el equipo.",
                cerrada=False,
                tiene_a_consultar=True,
            ),
            AgentOutcome(
                kind="fuera_de_catalogo",
                message="Eso no lo vendemos, somos de perfumería y peluquería.",
                cerrada=False,
                tiene_a_consultar=False,
            ),
        ]
    )

    class _FakeAgent:
        def handle(self, **kwargs):
            return next(outcomes)

    monkeypatch.setattr(conversation_service, "get_agent", lambda: _FakeAgent())

    conversation_service.handle_message(
        IncomingMessage(customer_id="telegram:111", channel=Channel.TELEGRAM, text="Tienen tintura Igora?")
    )
    assert len(tg.sent) == 1
    assert "a_consultar" in tg.sent[0][1]

    # La conversación NO quedó derivada ni silenciada: el segundo mensaje (fuera_del_rubro) se procesa y NO alerta
    conversation_service.handle_message(
        IncomingMessage(customer_id="telegram:111", channel=Channel.TELEGRAM, text="Y venden empanadas?")
    )
    assert len(tg.sent) == 1
    with SessionLocal() as session:
        conv = session.scalar(select(ConversationRecord).where(ConversationRecord.customer_id == "telegram:111"))
        assert conv is not None
        assert conv.status == "abierta"
        assert conv.derivation_reason == "a_consultar"
        conv_id = conv.id

    # Aparece en Pendientes (state="derivada"), en `a_consultar`, en `todas` y en el summary
    assert dashboard_service.get_summary().pending_derivations_count == 1
    assert [c.id for c in dashboard_service.get_conversations(state="derivada")] == [conv_id]
    assert [c.id for c in dashboard_service.get_conversations(state="a_consultar")] == [conv_id]
    assert conv_id in [c.id for c in dashboard_service.get_conversations(state="todas")]
    res = dashboard_service.resolve_conversation(
        conv_id,
        ConversationResolveRequest(
            resolution_type="producto_no_encontrado",
            message="Te conseguimos Igora Royal a pedido para el viernes.",
            reactivate_bot=True,
        ),
    )
    assert res.status == "abierta"
    assert len(tg.sent) == 2
    assert tg.sent[1][0] == 111
    # Una vez atendida, sale de Pendientes y aparece en Atendidas y Consultas
    assert dashboard_service.get_conversations(state="derivada") == []
    assert [c.id for c in dashboard_service.get_conversations(state="atendidas")] == [conv_id]
    assert [c.id for c in dashboard_service.get_conversations(state="a_consultar")] == [conv_id]


def test_alerta_a_consultar_se_deduplica_en_turnos_siguientes(monkeypatch):
    """CA-298: si la conversación ya quedó marcada `a_consultar`, turnos siguientes no repiten la alerta (RF-171)."""
    monkeypatch.setenv("OPERATOR_TELEGRAM_CHAT_ID", "-100999888")
    get_settings.cache_clear()
    tg = _FakeTelegram()
    monkeypatch.setattr(telegram_service, "get_client", lambda: tg)

    class _FakeAgent:
        def handle(self, **kwargs):
            return AgentOutcome(
                kind="borrador",
                message="Te armé la propuesta y consulto lo faltante.",
                cerrada=False,
                tiene_a_consultar=True,
            )

    monkeypatch.setattr(conversation_service, "get_agent", lambda: _FakeAgent())

    conversation_service.handle_message(
        IncomingMessage(customer_id="telegram:222", channel=Channel.TELEGRAM, text="Tienen tintura Igora?")
    )
    conversation_service.handle_message(
        IncomingMessage(customer_id="telegram:222", channel=Channel.TELEGRAM, text="Sumame también 2 shampoos Nordika")
    )
    assert len(tg.sent) == 1
    assert "a_consultar" in tg.sent[0][1]


def test_silencio_transcribe_audio_y_lee_imagen_con_fallback(monkeypatch):
    """CA-292: en silencio transcribe/lee medios con lector activo y cae a marcador si falla o está apagado."""
    now = datetime.now(UTC)
    with SessionLocal() as session:
        conv = ConversationRecord(
            customer_id="telegram:222",
            channel="telegram",
            status="derivada",
            derivation_reason="reclamo",
            created_at=now,
            updated_at=now,
        )
        session.add(conv)
        session.commit()
        conv_id = conv.id

    # 1. Audio con lector habilitado -> guarda transcripción legible y marca silenced=True
    monkeypatch.setenv("AUDIO_ENABLED", "true")
    get_settings.cache_clear()
    monkeypatch.setattr(
        message_service,
        "preparar",
        lambda msg: SimpleNamespace(texto="Me llegó roto un shampoo", lectura=None, mensaje_id="m1"),
    )
    reply = conversation_service.handle_message(
        IncomingMessage(
            customer_id="telegram:222", channel=Channel.TELEGRAM, type=MessageType.AUDIO, media_url="telegram:f1"
        )
    )
    assert reply.text == ""

    # 2. Imagen con lector apagado -> cae a "[imagen]"
    monkeypatch.delenv("LLM_VISION_PROVIDER", raising=False)
    get_settings.cache_clear()
    conversation_service.handle_message(
        IncomingMessage(
            customer_id="telegram:222", channel=Channel.TELEGRAM, type=MessageType.IMAGE, media_url="telegram:f2"
        )
    )

    # 3. Audio con lector habilitado pero fallando -> cae a "[audio]" sin romper
    monkeypatch.setattr(message_service, "preparar", lambda msg: (_ for _ in ()).throw(RuntimeError("boom")))
    conversation_service.handle_message(
        IncomingMessage(
            customer_id="telegram:222", channel=Channel.TELEGRAM, type=MessageType.AUDIO, media_url="telegram:f3"
        )
    )

    detail = dashboard_service.get_conversation_detail(conv_id)
    contents = [m.content for m in detail.messages]
    assert "[audio transcripto] Me llegó roto un shampoo" in contents
    assert "[imagen]" in contents
    assert "[audio]" in contents
    assert detail.silenced_messages_count == 3


def test_summary_y_cola_derivaciones_sla_historial_y_silenciados():
    """CA-293: summary cuenta activas vs vencidas; cola trae SLA, is_expired, silenced_messages_count e historial."""
    now = datetime.now(UTC)
    with SessionLocal() as session:
        activa = ConversationRecord(
            customer_id="telegram:301",
            channel="telegram",
            status="derivada",
            derivation_reason="condicion_comercial",
            created_at=now - timedelta(hours=1),
            updated_at=now - timedelta(minutes=30),
        )
        vencida = ConversationRecord(
            customer_id="telegram:302",
            channel="telegram",
            status="derivada",
            derivation_reason="solicitud_humano",
            created_at=now - timedelta(hours=30),
            updated_at=now - timedelta(hours=26),
        )
        resuelta = ConversationRecord(
            customer_id="telegram:303",
            channel="telegram",
            status="resuelta",
            derivation_reason="reclamo",
            resolution_type="reclamo",
            created_at=now - timedelta(hours=5),
            updated_at=now - timedelta(hours=4),
        )
        session.add_all([activa, vencida, resuelta])
        session.commit()
        activa_id, vencida_id, resuelta_id = activa.id, vencida.id, resuelta.id

    # Agregamos un mensaje silenciado a la activa
    agent = norma_agent.get_agent()
    agent.graph.update_state(
        {"configurable": {"thread_id": str(activa_id)}},
        {"messages": [HumanMessage(content="Hola, siguen ahí?", additional_kwargs={"silenced": True})]},
    )

    summary = dashboard_service.get_summary()
    assert summary.pending_derivations_count == 1
    assert summary.expired_derivations_count == 1

    pendientes = {c.id: c for c in dashboard_service.get_conversations(state="derivada")}
    assert set(pendientes) == {activa_id}
    assert pendientes[activa_id].is_expired is False
    assert pendientes[activa_id].waiting_minutes is not None and pendientes[activa_id].waiting_minutes >= 29
    assert pendientes[activa_id].silenced_messages_count == 1

    no_resueltas = {c.id: c for c in dashboard_service.get_conversations(state="no_resueltas")}
    assert set(no_resueltas) == {vencida_id}
    assert no_resueltas[vencida_id].is_expired is True

    resueltas = [c.id for c in dashboard_service.get_conversations(state="atendidas")]
    assert resueltas == [resuelta_id]

    historial = {c.id for c in dashboard_service.get_conversations(state="todas")}
    assert historial == {activa_id, vencida_id, resuelta_id}


def test_archivar_derivacion_vencida_sin_enviar_mensaje(monkeypatch):
    """CA-294: archivar una derivación vencida pasa a `resuelta` sin enviar Telegram ni cerrar conversaciones nuevas."""
    tg = _FakeTelegram()
    monkeypatch.setattr(telegram_service, "get_client", lambda: tg)
    now = datetime.now(UTC)
    with SessionLocal() as session:
        vencida = ConversationRecord(
            customer_id="telegram:401",
            channel="telegram",
            status="derivada",
            derivation_reason="solicitud_humano",
            created_at=now - timedelta(hours=30),
            updated_at=now - timedelta(hours=28),
        )
        nueva_abierta = ConversationRecord(
            customer_id="telegram:401",
            channel="telegram",
            status="abierta",
            created_at=now - timedelta(minutes=10),
            updated_at=now - timedelta(minutes=5),
        )
        session.add_all([vencida, nueva_abierta])
        session.commit()
        vencida_id, nueva_id = vencida.id, nueva_abierta.id

    res = dashboard_service.resolve_conversation(
        vencida_id,
        ConversationResolveRequest(
            resolution_type="mensaje_directo",
            message=None,
            operator_notes="Archivada por vencimiento >24h",
            reactivate_bot=False,
            close_conversation=True,
        ),
    )
    assert res.status == "resuelta"
    assert tg.sent == []

    with SessionLocal() as session:
        assert session.get(ConversationRecord, nueva_id).status == "abierta"


def test_detalle_conversacion_expone_pending_draft_con_stock():
    """CA-295: get_conversation_detail expone `pending_draft` con stock, subtotal, descuento y total."""
    now = datetime.now(UTC)
    with SessionLocal() as session:
        conv = ConversationRecord(
            customer_id="telegram:501",
            channel="telegram",
            status="derivada",
            derivation_reason="condicion_comercial",
            discount_percentage=Decimal("10"),
            created_at=now,
            updated_at=now,
        )
        session.add(conv)
        session.flush()
        draft = DraftRecord(
            draft_id="DRF-TEST01",
            version=1,
            conversation_id=conv.id,
            customer_id=conv.customer_id,
            channel="telegram",
            items=[
                {
                    "sku": "SKU-SH-900",
                    "product_name": "SHAMPOO KERATINA",
                    "presentation": "X 900 ML",
                    "quantity": 2,
                    "unit_price": "10000.00",
                }
            ],
            notes="Retiro mañana",
            total=Decimal("18000.00"),
            status=DraftStatus.PENDING_CONFIRMATION.value,
        )
        session.add(draft)
        session.commit()
        conv_id = conv.id

    detail = dashboard_service.get_conversation_detail(conv_id)
    assert detail.pending_draft is not None
    assert detail.pending_draft.draft_id == "DRF-TEST01"
    assert detail.pending_draft.subtotal == Decimal("20000.00")
    assert detail.pending_draft.discount_percentage == 10.0
    assert detail.pending_draft.total == Decimal("18000.00")
    assert len(detail.pending_draft.items) == 1
    assert detail.pending_draft.items[0].available_stock == 10


def test_editar_carrito_en_resolve_valida_actualiza_y_descarta(monkeypatch):
    """CA-296: editar `items` en /resolve valida SKU/stock (422), versiona DraftRecord y sincroniza LangGraph."""
    tg = _FakeTelegram()
    monkeypatch.setattr(telegram_service, "get_client", lambda: tg)
    now = datetime.now(UTC)
    with SessionLocal() as session:
        conv = ConversationRecord(
            customer_id="telegram:601",
            channel="telegram",
            status="derivada",
            derivation_reason="condicion_comercial",
            created_at=now,
            updated_at=now,
        )
        session.add(conv)
        session.flush()
        draft = DraftRecord(
            draft_id="DRF-CART01",
            version=1,
            conversation_id=conv.id,
            customer_id=conv.customer_id,
            channel="telegram",
            items=[
                {
                    "sku": "SKU-SH-900",
                    "product_name": "SHAMPOO KERATINA",
                    "quantity": 2,
                    "unit_price": "10000.00",
                }
            ],
            total=Decimal("20000.00"),
            status=DraftStatus.PENDING_CONFIRMATION.value,
        )
        session.add(draft)
        session.commit()
        conv_id = conv.id

    # 1. SKU inexistente -> 422 sin efectos
    with pytest.raises(HTTPException) as exc_info:
        dashboard_service.resolve_conversation(
            conv_id,
            ConversationResolveRequest(
                resolution_type="sustitucion_stock",
                items=[DraftItemInput(sku="SKU-NO-EXISTE", quantity=1)],
                reactivate_bot=False,
            ),
        )
    assert exc_info.value.status_code == 422
    assert tg.sent == []

    # 2. Exceso de stock -> 422 sin efectos
    with pytest.raises(HTTPException) as exc_info2:
        dashboard_service.resolve_conversation(
            conv_id,
            ConversationResolveRequest(
                resolution_type="sustitucion_stock",
                items=[DraftItemInput(sku="SKU-AC-900", quantity=99)],
                reactivate_bot=False,
            ),
        )
    assert exc_info2.value.status_code == 422

    # 3. Edición válida (cambia cantidad de SKU-SH-900 a 3 y agrega 2 de SKU-AC-900 con 10% desc)
    # Subtotal = 3*10000 + 2*8000 = 46000; 10% desc = 4600; total = 41400
    detail = dashboard_service.resolve_conversation(
        conv_id,
        ConversationResolveRequest(
            resolution_type="descuento_volumen",
            message="Te ajusté el carrito con 10% de descuento.",
            discount_percentage=10.0,
            items=[
                DraftItemInput(sku="SKU-SH-900", quantity=3),
                DraftItemInput(sku="SKU-AC-900", quantity=2),
            ],
            reactivate_bot=False,
            close_conversation=False,
        ),
    )
    assert detail.pending_draft is not None
    assert detail.pending_draft.version == 2
    assert detail.pending_draft.subtotal == Decimal("46000.00")
    assert detail.pending_draft.total == Decimal("41400.00")
    assert len(tg.sent) == 1
    assert "SHAMPOO KERATINA" in tg.sent[0][1]
    assert "ACONDICIONADOR KERATINA" in tg.sent[0][1]

    # LangGraph sincronizado con propuesta v2 y propuesta_pendiente_mostrar=True
    st = norma_agent.get_agent().graph.get_state({"configurable": {"thread_id": str(conv_id)}})
    assert st.values["propuesta"]["version"] == 2
    assert st.values["propuesta_pendiente_mostrar"] is True

    # 4. Vaciar carrito (`items=[]`) descarta el borrador pendiente
    detail2 = dashboard_service.resolve_conversation(
        conv_id,
        ConversationResolveRequest(
            resolution_type="mensaje_directo",
            items=[],
            reactivate_bot=False,
            close_conversation=True,
        ),
    )
    assert detail2.pending_draft is None
    assert detail2.status == "resuelta"


def test_verificar_claves_reporta_alertas_operador(monkeypatch, capsys):
    """CA-297: verificar_claves informa si OPERATOR_TELEGRAM_CHAT_ID está configurado o desactivado."""
    monkeypatch.setattr(telegram_service, "get_client", lambda: _FakeTelegram())
    monkeypatch.setenv("TELEGRAM_ALLOWED_USER_IDS", "12345")
    monkeypatch.delenv("OPERATOR_TELEGRAM_CHAT_ID", raising=False)
    get_settings.cache_clear()
    assert verificar_claves.check_telegram() is True
    out1 = capsys.readouterr().out
    assert "sin OPERATOR_TELEGRAM_CHAT_ID" in out1

    monkeypatch.setenv("OPERATOR_TELEGRAM_CHAT_ID", "-100123456")
    get_settings.cache_clear()
    assert verificar_claves.check_telegram() is True
    out2 = capsys.readouterr().out
    assert "OPERATOR_TELEGRAM_CHAT_ID configurado" in out2
    assert "-100123456" not in out2


def test_detalle_filtra_bloques_internos_function_call():
    """El historial visible del Dashboard oculta bloques internos function_call/reasoning de Responses API."""
    from langchain_core.messages import AIMessage

    now = datetime.now(UTC)
    with SessionLocal() as session:
        conv = ConversationRecord(
            customer_id="telegram:701",
            channel="telegram",
            status="derivada",
            derivation_reason="condicion_comercial",
            created_at=now,
            updated_at=now,
        )
        session.add(conv)
        session.commit()
        conv_id = conv.id

    agent = norma_agent.get_agent()
    agent.graph.update_state(
        {"configurable": {"thread_id": str(conv_id)}},
        {
            "messages": [
                HumanMessage(content="Quiero 2 shampoo keratina nordika 900"),
                AIMessage(
                    content=[
                        {"type": "reasoning", "summary": "buscando producto"},
                        {
                            "type": "function_call",
                            "name": "search_products",
                            "arguments": '{"query":"shampoo"}',
                            "status": "completed",
                        },
                    ]
                ),
                AIMessage(content="Te armé la propuesta con 2 shampoo keratina."),
            ]
        },
    )

    detail = dashboard_service.get_conversation_detail(conv_id)
    assert [m.role for m in detail.messages] == ["cliente", "norma"]
    assert all("function_call" not in m.content for m in detail.messages)
    assert detail.messages[1].content == "Te armé la propuesta con 2 shampoo keratina."
