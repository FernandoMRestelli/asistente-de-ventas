"""Esquemas para el dashboard operativo (RF-22 a RF-25, RF-80 a RF-83)."""

from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, Field

from internal.schemas.order_schema import MAX_LINE_NOTE_LENGTH, MAX_ORDER_NOTES_LENGTH, MAX_QUANTITY, OrderStatus


class DashboardSummary(BaseModel):
    orders_today: int = Field(ge=0)
    orders_by_status: dict[str, int]
    distinct_products_today: int = Field(ge=0)
    low_stock_products_count: int = Field(ge=0)
    low_stock_skus: list[str] = Field(default_factory=list)
    pending_derivations_count: int = Field(default=0, ge=0)
    expired_derivations_count: int = Field(default=0, ge=0)
    period: str = "all"


class DashboardOrderLineItem(BaseModel):
    sku: str
    product_name: str
    presentation: str | None = None
    quantity: int
    unit_price: Decimal | None = None
    subtotal: Decimal


class DashboardOrderItem(BaseModel):
    order_id: str
    created_at: datetime
    customer_id: str
    channel: str
    status: str
    notes: str | None = None
    items_summary: str
    items: list[DashboardOrderLineItem] = Field(default_factory=list)
    subtotal: Decimal | None = None
    discount_percentage: float | None = None
    total: Decimal
    stock_applied: bool = False
    read_only: bool = False  # solo está en la copia de Sheet 2: no se puede cambiar de estado (RF-82)


class DashboardStockItem(BaseModel):
    sku: str
    name: str
    brand: str | None = None
    presentation: str | None = None
    category: str | None = None
    price: Decimal
    stock: int
    min_stock: int
    is_low_stock: bool


class DashboardDraftLineItem(BaseModel):
    sku: str
    product_name: str
    presentation: str | None = None
    quantity: int
    unit_price: Decimal
    subtotal: Decimal
    available_stock: int | None = None
    note: str | None = None


class DashboardPendingDraft(BaseModel):
    draft_id: str
    version: int
    items: list[DashboardDraftLineItem] = Field(default_factory=list)
    subtotal: Decimal
    discount_percentage: float | None = None
    total: Decimal
    notes: str | None = None


class DraftItemInput(BaseModel):
    sku: str = Field(min_length=1, description="SKU exacto del catálogo")
    quantity: int = Field(gt=0, le=MAX_QUANTITY, description="Cantidad de unidades")
    note: str | None = Field(default=None, max_length=MAX_LINE_NOTE_LENGTH, description="Nota de la línea (ej. tono)")


class DashboardConversationItem(BaseModel):
    id: int
    customer_id: str
    channel: str
    status: str
    derivation_reason: str | None = None
    discount_percentage: float | None = None
    operator_notes: str | None = None
    order_notes: str | None = None
    resolution_type: str | None = None
    waiting_minutes: int | None = None
    is_expired: bool = False
    silenced_messages_count: int = 0
    created_at: datetime
    updated_at: datetime


class ConversationMessageItem(BaseModel):
    role: Literal["cliente", "norma", "operador"]
    content: str
    timestamp: datetime | None = None


class ConversationDetailResponse(BaseModel):
    id: int
    customer_id: str
    channel: str
    status: str
    derivation_reason: str | None = None
    discount_percentage: float | None = None
    operator_notes: str | None = None
    order_notes: str | None = None
    resolution_type: str | None = None
    waiting_minutes: int | None = None
    is_expired: bool = False
    silenced_messages_count: int = 0
    pending_draft: DashboardPendingDraft | None = None
    created_at: datetime
    updated_at: datetime
    messages: list[ConversationMessageItem] = Field(default_factory=list)


class ConversationResolveRequest(BaseModel):
    resolution_type: str = Field(description="Tipo de resolución comercial")
    message: str | None = Field(default=None, description="Mensaje a enviar al cliente")
    discount_percentage: float | None = Field(
        default=None, ge=0, le=100, description="Porcentaje de descuento autorizado"
    )
    order_notes: str | None = Field(
        default=None,
        max_length=MAX_ORDER_NOTES_LENGTH,
        description="Acuerdos operativos confirmados para el pedido (visibles en la propuesta, orden y planilla)",
    )
    operator_notes: str | None = Field(
        default=None, description="Notas internas del operador (solo dashboard; nunca van al cliente ni al pedido)"
    )
    items: list[DraftItemInput] | None = Field(
        default=None,
        description="Ítems actualizados del borrador (None = sin cambios; [] = descartar borrador pendiente)",
    )
    reactivate_bot: bool = Field(
        default=True, description="Si es True, levanta el silencio y reactiva al Asistente de ventas"
    )
    close_conversation: bool = Field(
        default=False,
        description="Si es True (y reactivate_bot es False), cierra la conversación en estado 'resuelta'",
    )


class UpdateOrderStatusInput(BaseModel):
    status: OrderStatus


class TimeSeriesPoint(BaseModel):
    period_key: str
    period_label: str
    revenue: Decimal
    orders_count: int = Field(ge=0)
    units_count: int = Field(default=0, ge=0)


class BreakdownItem(BaseModel):
    name: str
    revenue: Decimal
    units: int = Field(ge=0)
    orders_count: int = Field(ge=0)
    percentage: float = Field(ge=0)


class TopProductItem(BaseModel):
    sku: str
    name: str
    brand: str
    category: str
    units: int = Field(ge=0)
    revenue: Decimal


class DashboardMetrics(BaseModel):
    total_revenue: Decimal
    completed_revenue: Decimal
    in_progress_revenue: Decimal = Decimal("0.00")
    cancelled_revenue: Decimal = Decimal("0.00")
    average_ticket: Decimal
    active_orders_count: int = Field(ge=0)
    completed_orders_count: int = Field(default=0, ge=0)
    in_progress_orders_count: int = Field(default=0, ge=0)
    cancelled_orders_count: int = Field(ge=0)
    cancellation_rate: float = Field(ge=0)
    completion_rate: float = Field(default=0.0, ge=0)
    catalog_valuation: Decimal
    stock_health_pct: float = Field(default=100.0, ge=0)
    healthy_stock_count: int = Field(default=0, ge=0)
    total_catalog_count: int = Field(default=0, ge=0)
    granularity: Literal["day", "week", "month", "year"]
    breakdown_by: Literal["category", "brand"]
    period: Literal["all", "today", "yesterday", "7d", "30d", "custom"] = "all"
    date_from: date | None = None
    date_to: date | None = None
    channel: str | None = None
    time_series: list[TimeSeriesPoint]
    breakdown: list[BreakdownItem]
    status_breakdown: list[BreakdownItem] = Field(default_factory=list)
    channel_breakdown: list[BreakdownItem] = Field(default_factory=list)
    top_products: list[TopProductItem]
    no_movement_products: list[DashboardStockItem] = Field(default_factory=list)


class DashboardDemoStatus(BaseModel):
    dev_tools_enabled: bool
    demo_active: bool
    demo_orders_count: int = Field(default=0, ge=0)
    demo_conversations_count: int = Field(default=0, ge=0)
    reset_enabled: bool = True
    demo_auth_active: bool = False
    demo_telegram_bot: str | None = None
    demo_mlflow_url: str | None = None


class DashboardDemoEnableRequest(BaseModel):
    ordenes: int = Field(default=600, ge=10, le=2000)
    semilla: int = Field(default=42)


class DashboardDevResetRequest(BaseModel):
    confirm: str = Field(description="Debe ser exactamente 'BORRAR' para confirmar el vaciado en desarrollo")


class DashboardDevResetResponse(BaseModel):
    orders_deleted: int = Field(default=0, ge=0)
    drafts_deleted: int = Field(default=0, ge=0)
    conversations_deleted: int = Field(default=0, ge=0)
    csv_orders_removed: int = Field(default=0, ge=0)
    csv_lines_removed: int = Field(default=0, ge=0)
    sheet_orders_removed: int = Field(default=0, ge=0)
    sheet_lines_removed: int = Field(default=0, ge=0)
