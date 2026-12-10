"""Portada pública: enlaces reales, sin crear sesiones ni llamar al modelo."""

from html.parser import HTMLParser

import pytest
from fastapi.testclient import TestClient

from internal.config import get_settings
from internal.main import app
from internal.services.demo_session_service import COOKIE, DemoSessions


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []
        self.words = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.hrefs.append(dict(attrs).get("href", ""))

    def handle_data(self, data):
        self.words.append(data)


@pytest.fixture(autouse=True)
def demo(monkeypatch, tmp_path):
    monkeypatch.setenv("PUBLIC_DEMO_ENABLED", "true")
    monkeypatch.setenv("PUBLIC_DEMO_DIR", str(tmp_path / "landing"))
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def test_tres_accesos_con_identidad_y_flujo():
    """CA-328/CA-330: los accesos van al chat web, dashboard propio y flujo, no a Telegram."""
    web = TestClient(app)
    response = web.get("/demo")
    assert response.status_code == 200
    parser = Links()
    parser.feed(response.text)
    visible = " ".join(" ".join(parser.words).split())
    assert "Conversar con el Asistente de ventas" in visible
    assert {"/demo/chat", "/demo/dashboard", "#como-funciona"} <= set(parser.hrefs)
    assert not any("t.me" in href for href in parser.hrefs)
    assert "Norma" not in visible
    assert "se registra únicamente después de tu confirmación" in visible
    assert "Integrable con WhatsApp, Telegram y otros servicios de mensajería" in visible
    assert web.get("/demo/chat").status_code == 200
    assert web.get("/demo/dashboard").status_code == 200
    assert web.get("/demo/").status_code == 200


def test_portada_no_crea_cookie_ni_sesion_y_se_puede_desactivar(monkeypatch):
    """CA-329: no hay pruebas ni llamadas al modelo por visitar la portada o cargar CSS."""
    web = TestClient(app)
    for url in ("/demo", "/demo/assets/demo.css"):
        response = web.get(url)
        assert response.status_code == 200
        assert "set-cookie" not in response.headers
        assert "no-store" in response.headers["cache-control"]
    assert not web.cookies.get(COOKIE)
    with DemoSessions().registry() as db:
        assert db.execute("SELECT COUNT(*) FROM sessions").fetchone()[0] == 0
    monkeypatch.setenv("PUBLIC_DEMO_ENABLED", "false")
    get_settings.cache_clear()
    assert web.get("/demo").status_code == 404
