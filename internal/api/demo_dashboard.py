"""Superficie operativa limitada al sandbox de la cookie, sin credenciales del operador."""

import asyncio
from datetime import date
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from internal.api.demo import enabled, same_origin
from internal.demo_context import current_demo
from internal.services import dashboard_service, excel_service, order_service
from internal.services.demo_session_service import COOKIE, DemoSessions

router = APIRouter(prefix="/demo/api/operational", dependencies=[Depends(enabled)])


def label(customer_id: str) -> str:
    return "Tu pedido" if customer_id == current_demo.get().customer_id else "Cliente de ejemplo"


def public_orders(orders):
    return [order.model_copy(update={"customer_id": label(order.customer_id)}) for order in orders]


async def scoped(request: Request, operation, *, excel=False):
    sessions = DemoSessions()

    def run():
        return operation(), sessions.info()

    data, info = await asyncio.to_thread(sessions.run, request.cookies.get(COOKIE), run)
    headers = {"X-Demo-Expires-At": str(info["expires_at"]), "Cache-Control": "no-store"}
    if excel:
        headers["Content-Disposition"] = 'attachment; filename="pedidos-de-tu-prueba.xlsx"'
        return Response(
            data, headers=headers, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    return JSONResponse(jsonable_encoder(data), headers=headers)


@router.get("/summary")
async def summary(request: Request, period: Literal["all", "today", "yesterday", "7d", "30d"] = "all"):
    return await scoped(request, lambda: dashboard_service.get_summary(period=period))


@router.get("/orders")
async def orders(
    request: Request, status: str | None = None, limit: int = Query(100, ge=1, le=200), offset: int = Query(0, ge=0)
):
    return await scoped(
        request, lambda: public_orders(dashboard_service.get_orders(status=status, limit=limit, offset=offset))
    )


@router.get("/stock")
async def stock(request: Request, low: bool = False):
    return await scoped(request, lambda: dashboard_service.get_stock(low_only=low))


@router.get("/metrics")
async def metrics(
    request: Request,
    granularity: Literal["day", "week", "month", "year"] = "day",
    breakdown: Literal["category", "brand"] = "category",
    period: Literal["all", "today", "yesterday", "7d", "30d", "custom"] = "all",
    date_from: date | None = None,
    date_to: date | None = None,
    channel: str | None = None,
):
    return await scoped(
        request,
        lambda: dashboard_service.get_metrics(
            granularity=granularity,
            breakdown_by=breakdown,
            period=period,
            date_from=date_from,
            date_to=date_to,
            channel=channel,
        ),
    )


@router.get("/conversations")
async def conversations(request: Request, state: str | None = None):
    def load():
        return [
            item.model_copy(update={"customer_id": label(item.customer_id)})
            for item in dashboard_service.get_conversations(state=state)
        ]

    return await scoped(request, load)


@router.get("/conversations/{conversation_id}")
async def conversation(request: Request, conversation_id: int):
    def load():
        result = dashboard_service.get_conversation_detail(conversation_id)
        return result.model_copy(update={"customer_id": label(result.customer_id)})

    return await scoped(request, load)


@router.get("/demo/status")
async def demo_status(request: Request):
    return await scoped(
        request,
        lambda: {
            "dev_tools_enabled": False,
            "demo_active": True,
            "demo_auth_active": True,
            "reset_enabled": False,
            "demo_orders_count": 20,
        },
    )


@router.get("/orders/export")
async def export(request: Request):
    return await scoped(
        request, lambda: excel_service.build_orders_workbook(public_orders(order_service.list_orders())), excel=True
    )


@router.get("/orders/{order_id}")
async def detail(request: Request, order_id: str):
    def load():
        result = order_service.get_order(order_id)
        if result is None:
            raise HTTPException(404, "Pedido no encontrado en esta prueba.")
        return public_orders([result])[0]

    return await scoped(request, load)


class StateChange(BaseModel):
    model_config = ConfigDict(extra="forbid")
    status: str = Field(min_length=1, max_length=20)


@router.post("/orders/{order_id}/status", dependencies=[Depends(same_origin)])
async def state(request: Request, order_id: str, body: StateChange):
    def change():
        try:
            result = order_service.change_status(order_id, order_service.parse_status(body.status))
            return public_orders([result])[0]
        except order_service.OrderNotFoundError:
            raise HTTPException(404, "Pedido no encontrado en esta prueba.") from None
        except (ValueError, order_service.InvalidTransitionError) as exc:
            raise HTTPException(400, str(exc)) from None

    return await scoped(request, change)
