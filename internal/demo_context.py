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


current_demo: ContextVar[DemoContext | None] = ContextVar("current_demo", default=None)
