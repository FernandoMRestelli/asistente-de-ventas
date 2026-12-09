"""Adaptación web del servicio de conversación, exclusivamente dentro de un sandbox."""

import hashlib
import time
from datetime import UTC, datetime

from fastapi import HTTPException
from sqlalchemy import text

from internal.demo_context import current_demo
from internal.schemas.order_schema import Channel, IncomingMessage
from internal.services import conversation_service, demo_trace_service
from internal.services.demo_session_service import DemoSessions


def _db():
    scope = current_demo.get()
    if scope is None:
        raise RuntimeError("El chat de demo requiere un sandbox")
    with scope.engine.begin() as db:
        db.execute(
            text("""CREATE TABLE IF NOT EXISTS demo_messages (
            request_id TEXT PRIMARY KEY, digest TEXT NOT NULL, content TEXT NOT NULL,
            reply TEXT NOT NULL, created_at TEXT NOT NULL)""")
        )
    return scope.engine


def history() -> list[dict]:
    with _db().connect() as db:
        rows = db.execute(text("SELECT request_id, content, reply, created_at FROM demo_messages ORDER BY rowid"))
        return [dict(row._mapping) for row in rows]


def send(request_id: str, content: str, sessions: DemoSessions) -> dict:
    engine = _db()
    digest = hashlib.sha256(content.encode()).hexdigest()
    with engine.connect() as db:
        row = (
            db.execute(text("SELECT * FROM demo_messages WHERE request_id=:id"), {"id": request_id}).mappings().first()
        )
    if row:
        if row["digest"] != digest:
            raise HTTPException(409, "Este identificador ya se usó con otro mensaje.")
        return {"reply": row["reply"], "request_id": request_id, "session": sessions.info()}
    scope = current_demo.get()
    sid = scope.customer_id.removeprefix("demo:")
    with sessions.registry() as db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT * FROM sessions WHERE id = ?", (sid,)).fetchone()
        sessions._charge(db, row)
    started = time.perf_counter()
    reply = conversation_service.handle_message(
        IncomingMessage(
            customer_id=scope.customer_id,
            channel=Channel.WEB,
            text=content,
            external_id=request_id,
        )
    ).text
    demo_trace_service.record(request_id, round((time.perf_counter() - started) * 1000))
    if not reply:
        reply = (
            "Esta prueba quedó a la espera de atención humana, que no está disponible en la demo. "
            "Podés terminar la prueba e iniciar otra."
        )
    with engine.begin() as db:
        db.execute(
            text("INSERT INTO demo_messages VALUES (:id, :digest, :content, :reply, :created)"),
            {
                "id": request_id,
                "digest": digest,
                "content": content,
                "reply": reply,
                "created": datetime.now(UTC).isoformat(),
            },
        )
    return {"reply": reply, "request_id": request_id, "session": sessions.info()}
