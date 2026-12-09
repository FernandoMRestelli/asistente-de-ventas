"""Contexto por operación de demo; no modifica globals ni el entorno del servidor."""

from contextvars import ContextVar
from dataclasses import dataclass
from typing import Any


@dataclass
class DemoContext:
    settings: Any
    factory: Any
    engine: Any
    customer_id: str
    agent: Any = None
    trace: dict | None = None
    media: tuple[bytes, str] | None = None
    media_trace: dict | None = None


current_demo: ContextVar[DemoContext | None] = ContextVar("current_demo", default=None)


# Referencia interna fija: nunca se descarga ni acepta una URL elegida por el visitante.
UPLOAD_REFERENCE = "https://demo-upload.invalid/attachment"


def uploaded_media(reference: str) -> tuple[bytes, str] | None:
    scope = current_demo.get()
    if reference == UPLOAD_REFERENCE and scope is not None:
        return scope.media
    return None
