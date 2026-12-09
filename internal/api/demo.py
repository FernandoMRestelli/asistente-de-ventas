"""API pública de pruebas personales; no expone endpoints del operador."""

import asyncio
import json
import threading
from pathlib import Path
from typing import Literal
from urllib.parse import urlsplit
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel, ConfigDict, Field, ValidationError

from internal.config import get_settings
from internal.services import demo_chat_service, demo_media_service, demo_trace_service, inventory_service
from internal.services.demo_session_service import COOKIE, DemoSessions


def enabled() -> None:
    if not get_settings().public_demo_enabled:
        raise HTTPException(404, "Demo no disponible")


def same_origin(request: Request) -> None:
    origin = request.headers.get("origin") or request.headers.get("referer")
    try:
        parsed = urlsplit(origin or "")
        expected = urlsplit(get_settings().public_demo_origin or str(request.base_url))
    except ValueError:
        raise HTTPException(403, "Origen inválido") from None
    if (
        parsed.scheme not in {"http", "https"}
        or parsed.netloc != expected.netloc
        or parsed.scheme != expected.scheme
        or request.headers.get("sec-fetch-site") == "cross-site"
    ):
        raise HTTPException(403, "La operación debe iniciarse desde esta misma página.")
    if request.headers.get("content-type", "").split(";", 1)[0].strip() != "application/json":
        raise HTTPException(415, "Se requiere application/json")


router = APIRouter(prefix="/demo/api", tags=["demo personal"], dependencies=[Depends(enabled)])


def secure_cookie(request: Request) -> bool:
    return request.url.scheme == "https" or (get_settings().public_demo_origin or "").startswith("https://")


@router.post("/session", dependencies=[Depends(same_origin)])
async def create_session(request: Request, response: Response) -> dict:
    sessions = DemoSessions()
    # Una pestaña nueva comparte la misma prueba; iniciar de nuevo no deja pruebas huérfanas.
    old = request.cookies.get(COOKIE)
    if old:
        try:
            result = await asyncio.to_thread(sessions.run, old, sessions.info)
            response.headers["Cache-Control"] = "no-store"
            return result
        except HTTPException as exc:
            if exc.status_code != 410:
                raise
    token, result = await asyncio.to_thread(sessions.create)
    response.set_cookie(
        COOKIE,
        token,
        httponly=True,
        secure=secure_cookie(request),
        samesite="strict",
        path="/demo",
        max_age=get_settings().public_demo_max_minutes * 60,
    )
    response.headers["Cache-Control"] = "no-store"
    return result


@router.get("/session")
async def get_session(request: Request, response: Response) -> dict:
    sessions = DemoSessions()
    response.headers["Cache-Control"] = "no-store"
    return await asyncio.to_thread(sessions.run, request.cookies.get(COOKIE), sessions.info)


@router.get("/dashboard")
async def dashboard(request: Request, response: Response) -> dict:
    sessions = DemoSessions()
    response.headers["Cache-Control"] = "no-store"
    return await asyncio.to_thread(sessions.run, request.cookies.get(COOKIE), sessions.dashboard)


@router.post("/end", dependencies=[Depends(same_origin)])
async def end_session(request: Request, response: Response) -> dict:
    sessions = DemoSessions()
    if token := request.cookies.get(COOKIE):
        await asyncio.to_thread(sessions.end, token)
    response.delete_cookie(COOKIE, path="/demo", secure=secure_cookie(request), httponly=True, samesite="strict")
    response.headers["Cache-Control"] = "no-store"
    return {"ended": True}


async def cleanup_loop() -> None:
    while True:
        await asyncio.to_thread(DemoSessions().prune)
        await asyncio.sleep(60)


class WebMessage(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    request_id: UUID
    text: str = Field(min_length=1, max_length=4000)


_turns = threading.BoundedSemaphore(2)


def send_message(token: str | None, message: WebMessage) -> dict:
    if not _turns.acquire(blocking=False):
        raise HTTPException(429, "El asistente está atendiendo otras pruebas. Probá de nuevo en un momento.")
    try:
        sessions = DemoSessions()
        return sessions.run(token, lambda: demo_chat_service.send(str(message.request_id), message.text, sessions))
    finally:
        _turns.release()


@router.post("/messages", dependencies=[Depends(same_origin)])
async def chat_message(request: Request) -> dict:
    body = bytearray()
    async for chunk in request.stream():
        body.extend(chunk)
        if len(body) > 16384:
            raise HTTPException(413, "Mensaje demasiado grande")
    try:
        message = WebMessage.model_validate(json.loads(body))
    except (ValueError, ValidationError):
        raise HTTPException(422, "Se requiere texto (1–4000 caracteres) y request_id UUID, sin otros campos.") from None
    try:
        return await asyncio.to_thread(send_message, request.cookies.get(COOKIE), message)
    except HTTPException:
        raise
    except Exception:
        # No incluir argumentos del proveedor, claves ni texto del visitante en el error HTTP.
        raise HTTPException(503, "No pudimos procesar el mensaje. Podés reintentar con el mismo mensaje.") from None


class WebAttachment(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    request_id: UUID
    kind: Literal["audio", "image"]
    mime: str = Field(max_length=80)
    data: str = Field(min_length=1, max_length=demo_media_service.MAX_REQUEST_BYTES)
    caption: str = Field(default="", max_length=4000)


_uploads = threading.BoundedSemaphore(2)


def send_attachment(token: str | None, message: WebAttachment) -> dict:
    if not _turns.acquire(blocking=False):
        raise HTTPException(429, "El asistente está atendiendo otras pruebas. Probá en un momento.")
    try:
        sessions = DemoSessions()

        def process():
            attachment = demo_media_service.Attachment.decode(message.kind, message.mime, message.data)
            return demo_chat_service.send(str(message.request_id), message.caption, sessions, attachment)

        return sessions.run(token, process)
    finally:
        _turns.release()


@router.get("/capabilities")
async def media_capabilities(request: Request) -> dict:
    return await asyncio.to_thread(
        DemoSessions().run,
        request.cookies.get(COOKIE),
        demo_media_service.capabilities,
    )


@router.post("/attachments", dependencies=[Depends(same_origin)])
async def chat_attachment(request: Request) -> dict:
    # Rechaza sesiones inválidas antes de leer un archivo. No descarga URLs del visitante.
    await asyncio.to_thread(DemoSessions().run, request.cookies.get(COOKIE), lambda: None)
    if not _uploads.acquire(blocking=False):
        raise HTTPException(429, "Hay otros archivos en proceso. Probá de nuevo en un momento.")
    try:
        body = bytearray()
        async for chunk in request.stream():
            if len(body) + len(chunk) > demo_media_service.MAX_REQUEST_BYTES:
                raise HTTPException(413, "El archivo supera el tamaño permitido.")
            body.extend(chunk)
        try:
            message = WebAttachment.model_validate(json.loads(body))
        except (ValueError, ValidationError):
            raise HTTPException(
                422, "Adjunto inválido. Enviá un archivo y un identificador de reintento válido."
            ) from None
        try:
            return await asyncio.to_thread(send_attachment, request.cookies.get(COOKIE), message)
        except HTTPException:
            raise
        except Exception:
            raise HTTPException(503, "No pudimos procesar el archivo. Podés reintentar con el mismo adjunto.") from None
    finally:
        _uploads.release()


@router.get("/messages")
async def message_history(request: Request) -> list[dict]:
    return await asyncio.to_thread(DemoSessions().run, request.cookies.get(COOKIE), demo_chat_service.history)


@router.get("/catalog")
async def personal_catalog(request: Request) -> list[dict]:
    def catalog():
        return [
            product.model_dump(mode="json", include={"name", "brand", "presentation", "price", "stock"})
            for product in inventory_service.get_catalog()
        ]

    return await asyncio.to_thread(DemoSessions().run, request.cookies.get(COOKIE), catalog)


@router.get("/traces")
async def personal_traces(request: Request) -> dict:
    sessions = DemoSessions()
    return await asyncio.to_thread(
        sessions.run,
        request.cookies.get(COOKIE),
        lambda: {
            "traces": demo_trace_service.list_traces(),
            "session": sessions.info(),
        },
    )


pages = APIRouter(prefix="/demo", include_in_schema=False, dependencies=[Depends(enabled)])
FRONTEND = Path(__file__).resolve().parents[2] / "frontend/src/Demo"


@pages.get("")
@pages.get("/")
def landing_page():
    return FileResponse(FRONTEND / "index.html")


@pages.get("/chat")
def chat_page():
    return FileResponse(FRONTEND / "chat.html")


@pages.get("/traces")
def traces_page():
    return FileResponse(FRONTEND / "traces.html")


@pages.get("/dashboard")
def dashboard_page():
    from internal.services.demo_dashboard_view import resources

    return HTMLResponse(resources()["page"])


@pages.get("/assets/{filename}")
def asset(filename: str):
    from internal.services.demo_dashboard_view import resources

    generated = resources()
    if filename != "page" and filename in generated:
        return Response(generated[filename], media_type="text/css" if filename.endswith(".css") else "text/javascript")
    if filename in {"dashboard-personal.js", "dashboard-utilities.css", "chart-4.4.3.min.js"}:
        return FileResponse(FRONTEND / filename)
    if filename not in {"demo.css", "demo.js", "cosmetica-background.jpg"}:
        raise HTTPException(404)
    return FileResponse(FRONTEND / filename)
