"""Endpoints HTTP para el dashboard operativo (RF-22 a RF-25, etapa 06)."""

from datetime import date
from typing import Literal

from fastapi import APIRouter, Depends, Query

from internal.api.orders import require_operator
from internal.schemas.dashboard_schema import (
    ConversationDetailResponse,
    ConversationResolveRequest,
    DashboardConversationItem,
    DashboardDemoEnableRequest,
    DashboardDemoStatus,
    DashboardDevResetRequest,
    DashboardDevResetResponse,
    DashboardMetrics,
    DashboardOrderItem,
    DashboardStockItem,
    DashboardSummary,
)
from internal.services import dashboard_service

router = APIRouter(prefix="/dashboard", tags=["dashboard"], dependencies=[Depends(require_operator)])


@router.get("/summary", response_model=DashboardSummary)
def get_summary(
    period: Literal["all", "today", "yesterday", "7d", "30d"] = Query(default="all"),
) -> DashboardSummary:
    """Indicadores principales: pedidos por período, estados, productos y stock bajo (RF-22, CA-25)."""
    return dashboard_service.get_summary(period=period)


@router.get("/orders", response_model=list[DashboardOrderItem])
def get_orders(
    status: str | None = Query(default=None),
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
) -> list[DashboardOrderItem]:
    """Lista de últimos pedidos con filtros de estado y paginación (RF-23)."""
    return dashboard_service.get_orders(status=status, limit=limit, offset=offset)


@router.get("/stock", response_model=list[DashboardStockItem])
def get_stock(low: bool = Query(default=False)) -> list[DashboardStockItem]:
    """Catálogo con stock disponible neto y alerta de stock bajo (RF-23)."""
    return dashboard_service.get_stock(low_only=low)


@router.get(
    "/conversations",
    response_model=list[DashboardConversationItem],
)
def get_conversations(state: str | None = Query(default=None)) -> list[DashboardConversationItem]:
    """Conversaciones que requieren atención humana (ej. estado 'derivada') (RF-24)."""
    return dashboard_service.get_conversations(state=state)


@router.get(
    "/conversations/{conversation_id}",
    response_model=ConversationDetailResponse,
)
def get_conversation_detail(conversation_id: int) -> ConversationDetailResponse:
    """Detalle de una conversación con su historial de mensajes (RF-24)."""
    return dashboard_service.get_conversation_detail(conversation_id=conversation_id)


@router.post(
    "/conversations/{conversation_id}/resolve",
    response_model=ConversationDetailResponse,
)
def resolve_conversation(
    conversation_id: int,
    request: ConversationResolveRequest,
) -> ConversationDetailResponse:
    """Resuelve la derivación: autoriza condición comercial, responde al cliente y reactiva o no al bot."""
    return dashboard_service.resolve_conversation(conversation_id=conversation_id, request=request)


@router.get("/metrics", response_model=DashboardMetrics)
def get_metrics(
    granularity: Literal["day", "week", "month", "year"] = Query(default="day"),
    breakdown: Literal["category", "brand"] = Query(default="category"),
    period: Literal["all", "today", "yesterday", "7d", "30d", "custom"] = Query(default="all"),
    date_from: date | None = None,
    date_to: date | None = None,
    channel: str | None = Query(default=None),
) -> DashboardMetrics:
    """Métricas económicas, evolución de ventas y desglose por categoría o marca."""
    return dashboard_service.get_metrics(
        granularity=granularity,
        breakdown_by=breakdown,
        period=period,
        date_from=date_from,
        date_to=date_to,
        channel=channel,
    )


@router.get("/demo/status", response_model=DashboardDemoStatus)
def get_demo_status() -> DashboardDemoStatus:
    """Informa si el Modo Demo está activo y si las herramientas dev están habilitadas (RF-182)."""
    return DashboardDemoStatus(**dashboard_service.get_demo_status())


@router.post("/demo/enable", response_model=DashboardDemoStatus)
def enable_demo(request: DashboardDemoEnableRequest | None = None) -> DashboardDemoStatus:
    """Activa el Modo Demo no destructivo (solo APP_ENV=development) (RF-182)."""
    body = request or DashboardDemoEnableRequest()
    return DashboardDemoStatus(**dashboard_service.enable_demo_mode(ordenes=body.ordenes, semilla=body.semilla))


@router.post("/demo/disable", response_model=DashboardDemoStatus)
def disable_demo() -> DashboardDemoStatus:
    """Desactiva el Modo Demo borrando solo registros DEMO-* (solo APP_ENV=development) (RF-182)."""
    return DashboardDemoStatus(**dashboard_service.disable_demo_mode())


@router.post("/dev/reset", response_model=DashboardDevResetResponse)
def reset_dev_data(request: DashboardDevResetRequest) -> DashboardDevResetResponse:
    """Vacía base SQLite local, checkpoints, CSV locales y Google Sheet 2 en desarrollo (RF-183)."""
    return DashboardDevResetResponse(**dashboard_service.reset_dev_data(confirm=request.confirm))
