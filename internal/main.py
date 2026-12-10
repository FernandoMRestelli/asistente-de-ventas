"""Punto de entrada de la API. Ejecutar con: uvicorn internal.main:app --reload"""

import asyncio
import contextlib
import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import Depends, FastAPI, Header, HTTPException, status
from fastapi.responses import HTMLResponse, RedirectResponse

import internal.api.demo as demo
import internal.api.demo_dashboard as demo_dashboard
from internal.api import chat, dashboard, orders, telegram_webhook
from internal.api.orders import DEMO_BASIC_REALM, is_valid_demo_basic_auth
from internal.config import get_settings
from internal.services import conversation_service, dashboard_service, order_service, sheets_service

logger = logging.getLogger(__name__)

# Cada cuánto se reintentan las órdenes que no llegaron a la planilla (RF-53). Parámetro, no secreto (RNF-10)
SYNC_INTERVAL_SECONDS = 3 * 60


async def reintentar_pedidos_pendientes(intervalo: float) -> None:
    """Llama a `sync_pending_orders` cada `intervalo` segundos hasta que la cancelen (RF-53, RNF-04).

    Una pasada que falla queda en el log y no corta la tarea: la siguiente vuelve a probar.
    """
    while True:
        await asyncio.sleep(intervalo)
        try:
            synced = await asyncio.to_thread(order_service.sync_pending_orders)
        except Exception:
            logger.exception("Falló el reintento de pedidos pendientes; se vuelve a probar en %d s", intervalo)
            continue
        if synced:
            logger.info("Reintento de pedidos: %d órdenes llegaron a la planilla", synced)


ROOT_DIR = Path(__file__).resolve().parent.parent
DASHBOARD_HTML_PATH = ROOT_DIR / "frontend" / "src" / "Dashboard" / "index.html"


def maybe_auto_seed_demo(ordenes: int = 600, semilla: int = 42) -> bool:
    """Activa el Modo Demo no destructivo al arrancar si DEMO_AUTO_SEED=true fuera de producción (RF-185)."""
    settings = get_settings()
    if not settings.demo_auto_seed or settings.app_env == "production":
        return False
    estado = dashboard_service.get_demo_status()
    if estado.get("demo_active"):
        return False
    res = dashboard_service.enable_demo_mode(ordenes=ordenes, semilla=semilla)
    logging.getLogger("uvicorn.error").info(
        "DEMO_AUTO_SEED activo: %d órdenes DEMO cargadas", res.get("demo_orders_count", 0)
    )
    return True


def _require_demo_ui_auth(authorization: str | None = Header(default=None)) -> None:
    """Exige HTTP Basic Auth en la UI solo cuando DEMO_AUTH_USER/DEMO_AUTH_PASSWORD están activos (RF-184)."""
    if not get_settings().demo_basic_auth_enabled:
        return
    if not is_valid_demo_basic_auth(authorization):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario y contraseña requeridos para acceder a la demo",
            headers={"WWW-Authenticate": DEMO_BASIC_REALM},
        )


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    conversation_service.startup()
    # Con el logger de uvicorn, porque el de `internal` no está configurado en la API y el INFO no saldría (RF-163)
    logging.getLogger("uvicorn.error").info(sheets_service.describe_catalog())
    maybe_auto_seed_demo()
    app.state.reintento_pedidos = asyncio.create_task(reintentar_pedidos_pendientes(SYNC_INTERVAL_SECONDS))
    demo_cleanup = asyncio.create_task(demo.cleanup_loop()) if get_settings().public_demo_enabled else None
    try:
        yield
    finally:
        if demo_cleanup is not None:
            demo_cleanup.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await demo_cleanup
        app.state.reintento_pedidos.cancel()
        with contextlib.suppress(asyncio.CancelledError):
            await app.state.reintento_pedidos


app = FastAPI(title="Asistente de ventas", version=get_settings().app_version, lifespan=lifespan)

app.include_router(chat.router)
app.include_router(orders.router)
app.include_router(dashboard.router)
app.include_router(telegram_webhook.router)
app.include_router(demo.router)
app.include_router(demo_dashboard.router)
app.include_router(demo.pages)


@app.middleware("http")
async def demo_no_cache(request, call_next):
    response = await call_next(request)
    if request.url.path.startswith("/demo"):
        response.headers["Cache-Control"] = "no-store"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "same-origin"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; "
            "font-src 'self' https://fonts.gstatic.com; img-src 'self' data: blob:; media-src 'self' blob:; "
            "frame-ancestors 'none'; base-uri 'none'; form-action 'self'"
        )
    return response


@app.get("/health", tags=["health"])
def health() -> dict:
    return {"status": "ok"}


@app.get("/", include_in_schema=False, dependencies=[Depends(_require_demo_ui_auth)])
def root_redirect() -> RedirectResponse:
    """Redirige la raíz directamente al Dashboard operativo (RF-185)."""
    return RedirectResponse(url="/dashboard/ui")


@app.get(
    "/dashboard/ui",
    response_class=HTMLResponse,
    include_in_schema=False,
    dependencies=[Depends(_require_demo_ui_auth)],
)
@app.get(
    "/dashboard/app",
    response_class=HTMLResponse,
    include_in_schema=False,
    dependencies=[Depends(_require_demo_ui_auth)],
)
def dashboard_ui() -> HTMLResponse:
    if DASHBOARD_HTML_PATH.is_file():
        return HTMLResponse(content=DASHBOARD_HTML_PATH.read_text(encoding="utf-8"))
    return HTMLResponse(content="<h1>Dashboard UI no encontrado</h1>", status_code=404)
