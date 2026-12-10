"""Resumen de trazas del sandbox actual: nunca recibe un selector de otra sesión."""

import json
from datetime import UTC, datetime

from sqlalchemy import text

from internal.demo_context import current_demo


def connection():
    scope = current_demo.get()
    if scope is None:
        raise RuntimeError("Las trazas personales requieren un sandbox")
    with scope.engine.begin() as db:
        db.execute(text("CREATE TABLE IF NOT EXISTS demo_traces (request_id TEXT PRIMARY KEY, data TEXT NOT NULL)"))
    return scope.engine


def record(request_id: str, elapsed_ms: int) -> None:
    scope = current_demo.get()
    data = scope.trace or {
        "llm_calls": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "usage_complete": True,
        "tools": [],
        "skills": [],
        "errors": [],
        "via": "deterministico",
        "kind": "informacion",
        "latency_ms": elapsed_ms,
    }
    data = {
        **data,
        **({"media": scope.media_trace} if scope.media_trace is not None else {}),
        "request_id": request_id,
        "created_at": datetime.now(UTC).isoformat(),
        "provider": scope.settings.llm_provider if data["llm_calls"] else None,
        "model": scope.settings.llm_model if data["llm_calls"] else None,
    }
    with connection().begin() as db:
        db.execute(
            text("INSERT OR IGNORE INTO demo_traces VALUES (:id, :data)"),
            {
                "id": request_id,
                "data": json.dumps(data),
            },
        )


def list_traces() -> list[dict]:
    with connection().connect() as db:
        return [json.loads(row[0]) for row in db.execute(text("SELECT data FROM demo_traces ORDER BY rowid"))]
