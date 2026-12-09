"""API pública de pruebas personales; no expone endpoints del operador."""

import asyncio
from urllib.parse import urlsplit

from fastapi import APIRouter, Depends, HTTPException, Request, Response

from internal.config import get_settings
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
