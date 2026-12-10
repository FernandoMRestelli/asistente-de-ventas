"""Ayuda de catálogo de la demo: datos aislados y sin llamadas al modelo."""

from pathlib import Path

import pytest

from internal.agent import norma_agent
from internal.config import get_settings
from internal.services.demo_session_service import COOKIE, DemoSessions
from tests.test_demo_personal import confirm
from tests.test_demo_web_chat import HEADERS, start
from tests.test_seguridad_hooks import es_archivo_prohibido


@pytest.fixture(autouse=True)
def demo(monkeypatch, tmp_path):
    monkeypatch.setenv("PUBLIC_DEMO_ENABLED", "true")
    monkeypatch.setenv("PUBLIC_DEMO_DIR", str(tmp_path / "catalog"))
    monkeypatch.setenv("CATALOG_SHEET_ID", "catalogo-privado-no-consultar")
    monkeypatch.setenv("ORDERS_SHEET_ID", "pedidos-privados-no-escribir")
    monkeypatch.setattr(norma_agent, "get_chat_model", lambda: pytest.fail("El catálogo no usa modelos"))
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def test_catalogo_propio_no_consume_turnos_y_no_cruza_stock():
    """CA-334: precio/stock salen del sandbox; confirmar en A no modifica B ni usa Sheets/LLM."""
    a, b = start(), start()
    before = a.get("/demo/api/session").json()["remaining_turns"]
    catalog = a.get("/demo/api/catalog")
    assert catalog.status_code == 200
    assert "no-store" in catalog.headers["cache-control"]
    products = catalog.json()
    assert len(products) > 100
    assert set(products[0]) == {"name", "brand", "presentation", "price", "stock"}
    assert a.get("/demo/api/session").json()["remaining_turns"] == before
    sessions = DemoSessions()
    order = sessions.run(a.cookies.get(COOKIE), confirm)
    name = order.items[0].product_name
    base = next(p for p in products if p["name"] == name)
    own = next(p for p in a.get("/demo/api/catalog").json() if p["name"] == name)
    other = next(p for p in b.get("/demo/api/catalog").json() if p["name"] == name)
    assert own["stock"] == base["stock"] - 2
    assert other["stock"] == base["stock"]
    assert own["price"] == other["price"] == base["price"]
    assert a.post("/demo/api/end", headers=HEADERS, json={}).status_code == 200
    assert a.get("/demo/api/catalog").status_code == 410


def test_panel_y_mensaje_multimodal_con_fondo_compartido():
    """CA-335/CA-336: panel, explicación de alcance y fondo decorativo local, sin imágenes privadas."""
    web = start()
    response = web.get("/demo/chat")
    visible = " ".join(response.text.split())
    assert 'id="catalog-search"' in response.text
    assert 'id="catalog-products"' in response.text
    assert "La versión completa interpreta audios y listas escritas a mano" in visible
    assert "Podés enviar texto, audio o una foto cuando el lector esté habilitado" in visible
    assert web.get("/demo/assets/cosmetica-background.jpg").headers["content-type"] == "image/jpeg"
    assert web.get("/demo/assets/otra-imagen.jpg").status_code == 404
    js = web.get("/demo/assets/demo.js").text
    assert "innerHTML" not in js
    landing = " ".join(web.get("/demo").text.split())
    assert "Convertí el poder de los últimos modelos de inteligencia artificial" in landing
    assert "Conectalo con tu catálogo, precios y stock" in landing


def test_excepcion_multimedia_es_solo_para_el_asset_aprobado():
    """CA-335: la excepción no habilita otros nombres, fotos, audios ni archivos de clientes."""
    assert not es_archivo_prohibido(Path("frontend/src/Demo/cosmetica-background.jpg"))[0]
    for name in (
        "frontend/src/Demo/foto-cliente.jpg",
        "data/cosmetica-background.jpg",
        "frontend/src/Demo/pedido.ogg",
    ):
        assert es_archivo_prohibido(Path(name))[0]
