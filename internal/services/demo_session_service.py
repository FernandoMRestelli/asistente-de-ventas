"""Sandboxes de demo: recursos por visitante, leases y vencimiento persistente."""

import hashlib
import re
import secrets
import shutil
import sqlite3
import time
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

from fastapi import HTTPException
from sqlalchemy.orm import sessionmaker

from internal.config import get_settings
from internal.database.connection import SessionLocal, init_db, make_engine
from internal.database.models import OrderItemRecord, OrderRecord
from internal.demo_context import DemoContext, current_demo
from internal.services import dashboard_service, sheets_service

ROOT = Path(__file__).resolve().parents[2]
COOKIE = "sales_demo"


class DemoSessions:
    def __init__(self):
        self.settings = get_settings()
        self.root = Path(self.settings.public_demo_dir).resolve()

    @contextmanager
    def registry(self) -> Iterator[sqlite3.Connection]:
        self.root.mkdir(parents=True, exist_ok=True, mode=0o700)
        with sqlite3.connect(self.root / "sessions.sqlite", timeout=10) as db:
            db.row_factory = sqlite3.Row
            db.execute("CREATE TABLE IF NOT EXISTS sessions (id TEXT PRIMARY KEY, created REAL, seen REAL, turns INT)")
            db.execute("CREATE TABLE IF NOT EXISTS usage (day TEXT PRIMARY KEY, turns INT, starts INT)")
            yield db

    @contextmanager
    def lease(self, sid: str, *, blocking: bool = True):
        # Fuera del directorio de datos para no borrar un lock abierto. No contiene datos personales.
        lock = sqlite3.connect(self.root / f"{sid}.lock", timeout=70 if blocking else 0)
        try:
            try:
                lock.execute("BEGIN EXCLUSIVE")
            except sqlite3.OperationalError as exc:
                if "locked" not in str(exc):
                    raise
                if blocking:
                    raise HTTPException(429, "La prueba está procesando otro mensaje.") from None
                yield False
                return
            try:
                yield True
            finally:
                lock.rollback()
        finally:
            lock.close()

    def expired(self, row) -> bool:
        now = time.time()
        return (
            now - row["seen"] >= self.settings.public_demo_idle_minutes * 60
            or now - row["created"] >= self.settings.public_demo_max_minutes * 60
        )

    def remove(self, sid: str) -> None:
        if (self.root / sid).exists():
            shutil.rmtree(self.root / sid)
        with self.registry() as db:
            db.execute("DELETE FROM sessions WHERE id = ?", (sid,))

    def prune(self) -> None:
        with self.registry() as db:
            rows = db.execute("SELECT * FROM sessions").fetchall()
        for row in rows:
            if self.expired(row):
                with self.lease(row["id"], blocking=False) as acquired:
                    if not acquired:
                        continue
                    with self.registry() as db:
                        fresh = db.execute("SELECT * FROM sessions WHERE id = ?", (row["id"],)).fetchone()
                    if fresh and self.expired(fresh):
                        self.remove(row["id"])
        # Los tombstones de bloqueo no contienen tokens, chat ni pedidos; conservamos un día
        # para que un request que esperaba el lock antiguo no compita con uno nuevo.
        for path in self.root.glob("*.lock"):
            if time.time() - path.stat().st_mtime > 86400:
                with self.registry() as db:
                    exists = db.execute("SELECT 1 FROM sessions WHERE id = ?", (path.stem,)).fetchone()
                if not exists:
                    path.unlink(missing_ok=True)

    def create(self) -> tuple[str, dict]:
        self.prune()
        raw = secrets.token_urlsafe(32)
        sid = self.identifier(raw)
        day = datetime.now(UTC).date().isoformat()
        with self.registry() as db:
            db.execute("BEGIN IMMEDIATE")
            count = db.execute("SELECT COUNT(*) FROM sessions").fetchone()[0]
            if count >= self.settings.public_demo_max_sessions:
                raise HTTPException(429, "La demo está completa. Probá de nuevo en unos minutos.")
            db.execute("INSERT OR IGNORE INTO usage VALUES (?, 0, 0)", (day,))
            starts = db.execute("SELECT starts FROM usage WHERE day = ?", (day,)).fetchone()[0]
            if starts >= self.settings.public_demo_max_sessions * 10:
                raise HTTPException(429, "Se alcanzó el cupo diario de nuevas pruebas.")
            db.execute("UPDATE usage SET starts = starts + 1 WHERE day = ?", (day,))
            db.execute("INSERT INTO sessions VALUES (?, ?, ?, 0)", (sid, time.time(), time.time()))
        try:
            folder = self.root / sid
            folder.mkdir(mode=0o700)
            shutil.copyfile(ROOT / "data_example/catalogo_test.csv", folder / "catalogo.csv")
            result = self.run(raw, self._seed)
        except Exception:
            self.remove(sid)
            raise
        return raw, result

    @staticmethod
    def identifier(raw: str | None) -> str:
        if not raw or not re.fullmatch(r"[A-Za-z0-9_-]{43}", raw):
            raise HTTPException(410, "La prueba terminó o venció. Iniciá una nueva.")
        return hashlib.sha256(raw.encode()).hexdigest()

    def status(self, row) -> dict:
        return {
            "expires_at": min(
                row["seen"] + self.settings.public_demo_idle_minutes * 60,
                row["created"] + self.settings.public_demo_max_minutes * 60,
            ),
            "remaining_turns": max(0, self.settings.public_demo_max_turns - row["turns"]),
        }

    def run(self, raw: str | None, operation: Callable[[], Any], *, turn: bool = False):
        sid = self.identifier(raw)
        if not self.root.exists():
            raise HTTPException(410, "La prueba terminó o venció.")
        with self.registry() as db:
            if not db.execute("SELECT 1 FROM sessions WHERE id = ?", (sid,)).fetchone():
                raise HTTPException(410, "La prueba terminó o venció.")
        with self.lease(sid):
            with self.registry() as db:
                db.execute("BEGIN IMMEDIATE")
                row = db.execute("SELECT * FROM sessions WHERE id = ?", (sid,)).fetchone()
                if row is None:
                    raise HTTPException(410, "La prueba terminó o venció.")
                expired = self.expired(row)
                if not expired:
                    if turn:
                        self._charge(db, row)
                    db.execute("UPDATE sessions SET seen = ? WHERE id = ?", (time.time(), sid))
            if expired:
                self.remove(sid)
                raise HTTPException(410, "La prueba terminó o venció.")
            with self.scope(sid):
                result = operation()
            # No devolver resultados de un turno que superó el plazo absoluto.
            if time.time() - row["created"] >= self.settings.public_demo_max_minutes * 60:
                self.remove(sid)
                raise HTTPException(410, "La prueba venció durante el turno.")
            return result

    def _charge(self, db, row) -> None:
        day = datetime.now(UTC).date().isoformat()
        db.execute("INSERT OR IGNORE INTO usage VALUES (?, 0, 0)", (day,))
        total = db.execute("SELECT turns FROM usage WHERE day = ?", (day,)).fetchone()[0]
        if row["turns"] >= self.settings.public_demo_max_turns or total >= self.settings.public_demo_daily_turns:
            raise HTTPException(429, "Se alcanzó el cupo de mensajes de la demo.")
        db.execute("UPDATE sessions SET turns = turns + 1 WHERE id = ?", (row["id"],))
        db.execute("UPDATE usage SET turns = turns + 1 WHERE day = ?", (day,))

    @contextmanager
    def scope(self, sid: str):
        folder = self.root / sid
        if not folder.is_dir():
            raise HTTPException(410, "La prueba terminó o venció.")
        settings = self.settings.model_copy(
            update={
                "database_url": f"sqlite:///{folder / 'orders.sqlite'}",
                "checkpoint_db": str(folder / "checkpoints.sqlite"),
                "catalog_file": str(folder / "catalogo.csv"),
                "orders_file": str(folder / "pedidos.csv"),
                "order_lines_file": str(folder / "lineas.csv"),
                "catalog_sheet_id": None,
                "orders_sheet_id": None,
                "order_lines_worksheet": None,
                "google_credentials_file": None,
                "telegram_bot_token": None,
                "operator_telegram_chat_id": None,
                "mlflow_enabled": False,
                "mlflow_trace_text": False,
                "agent_orquestador": False,
                "agent_max_iterations": min(self.settings.agent_max_iterations, 6),
                "agent_max_seconds_per_turn": min(self.settings.agent_max_seconds_per_turn, 60),
                "agent_max_tokens_per_turn": min(self.settings.agent_max_tokens_per_turn or 16000, 16000),
            }
        )
        engine = make_engine(settings.database_url)
        scope = DemoContext(settings, sessionmaker(bind=engine, autoflush=False), engine, f"demo:{sid}")
        token = current_demo.set(scope)
        try:
            init_db()
            yield scope
        finally:
            try:
                if scope.agent is not None:
                    scope.agent.graph.checkpointer.conn.close()
            finally:
                try:
                    engine.dispose()
                finally:
                    current_demo.reset(token)

    def end(self, raw: str | None) -> None:
        sid = self.identifier(raw)
        if self.root.exists():
            with self.registry() as db:
                if not db.execute("SELECT 1 FROM sessions WHERE id = ?", (sid,)).fetchone():
                    return
            with self.lease(sid):
                self.remove(sid)

    def info(self) -> dict:
        scope = current_demo.get()
        sid = scope.customer_id.removeprefix("demo:")
        with self.registry() as db:
            row = db.execute("SELECT * FROM sessions WHERE id = ?", (sid,)).fetchone()
        return self.status(row)

    def _seed(self) -> dict:
        products = sheets_service.get_catalog()
        now = datetime.now(UTC)
        with SessionLocal() as db:
            for i in range(20):
                product = products[i % len(products)]
                order = OrderRecord(
                    order_id=f"ORD-{i + 1:04d}",
                    draft_id=f"ejemplo-{i}",
                    customer_id=f"ejemplo:{i}",
                    channel="web",
                    status=("Recibido", "Preparado", "Retirado", "Cancelado")[i % 4],
                    created_at=now - timedelta(hours=i + 1),
                    total=product.price,
                    stock_applied=True,
                    sheets_synced=True,
                    source="texto",
                )
                order.lines = [
                    OrderItemRecord(
                        position=0,
                        sku=product.sku,
                        product_name=product.name,
                        presentation=product.presentation,
                        quantity=1,
                        unit_price=product.price,
                        brand=product.brand,
                        category=product.category,
                    )
                ]
                db.add(order)
            db.commit()
        return self.info()

    def dashboard(self) -> dict:
        scope = current_demo.get()
        orders = dashboard_service.get_orders(limit=100)
        return {
            "summary": dashboard_service.get_summary().model_dump(mode="json"),
            "orders": [
                {
                    "order_id": order.order_id,
                    "created_at": order.created_at.isoformat(),
                    "status": order.status,
                    "items_summary": order.items_summary,
                    "total": str(order.total),
                    "own": order.customer_id == scope.customer_id,
                }
                for order in orders
            ],
            "stock": [item.model_dump(mode="json") for item in dashboard_service.get_stock()[:50]],
            "session": self.info(),
        }
