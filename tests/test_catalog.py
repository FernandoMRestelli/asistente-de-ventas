from decimal import Decimal
from pathlib import Path

import pytest
from pydantic import ValidationError

from internal.schemas.catalog_schema import Product, StockCheck


def test_product_rechaza_stock_negativo():
    """RF-14, RF-10: el stock de un producto no puede ser negativo."""
    with pytest.raises(ValidationError):
        Product(sku="A", name="x", price=Decimal("1"), stock=-5, min_stock=0)


@pytest.mark.parametrize("requested", [0, -3])
def test_stock_check_rechaza_cantidad_pedida_no_positiva(requested):
    """RF-10: la cantidad solicitada en StockCheck debe ser estrictamente positiva (> 0)."""
    with pytest.raises(ValidationError):
        StockCheck(sku="A", requested=requested, available=5)


@pytest.mark.parametrize("available", [-1, -9])
def test_stock_check_rechaza_disponible_negativo(available):
    """StockCheck no acepta disponibilidad negativa."""
    with pytest.raises(ValidationError):
        StockCheck(sku="A", requested=1, available=available)


def test_stock_check_is_enough():
    """Caso feliz: evalúa correctamente si hay suficiente stock disponible."""
    assert StockCheck(sku="A", requested=5, available=5).is_enough is True
    assert StockCheck(sku="A", requested=6, available=5).is_enough is False


def test_get_catalog_configurable_y_fallback(monkeypatch, tmp_path):
    """RF-07, RNF-13: sheets_service carga el catálogo del archivo configurado o fallback."""
    from internal.config import get_settings
    from internal.services import sheets_service

    # Crear catálogo temporal
    custom_csv = tmp_path / "custom_catalogo.csv"
    custom_csv.write_text(
        "sku,nombre,marca,presentacion,precio,stock,stock_minimo\n"
        "CUSTOM-01,Producto Custom,MarcaX,100 ml,500.00,10,2\n",
        encoding="utf-8",
    )

    monkeypatch.setenv("CATALOG_FILE", str(custom_csv))
    get_settings.cache_clear()
    products = sheets_service.get_catalog()
    assert len(products) == 1
    assert products[0].sku == "CUSTOM-01"

    # Archivo inexistente -> fallback al catálogo de ejemplo
    monkeypatch.setenv("CATALOG_FILE", str(tmp_path / "inexistente.csv"))
    get_settings.cache_clear()
    fallback_products = sheets_service.get_catalog()
    assert any(p.sku == "NOR-CO-60" for p in fallback_products)

    get_settings.cache_clear()

def test_get_catalog_stock_vacio_default_cero(monkeypatch, tmp_path):
    """RF-07: stock y stock_mínimo vacíos en el CSV se cargan como 0."""
    from internal.config import get_settings
    from internal.services import sheets_service

    custom_csv = tmp_path / "custom_stock_vacio.csv"
    custom_csv.write_text(
        "sku,nombre,marca,presentacion,precio,stock,stock_minimo\n"
        "EMPTY-01,Producto Vacio,MarcaX,100 ml,500.00,,\n",
        encoding="utf-8",
    )

    monkeypatch.setenv("CATALOG_FILE", str(custom_csv))
    get_settings.cache_clear()
    products = sheets_service.get_catalog()
    assert len(products) == 1
    assert products[0].sku == "EMPTY-01"
    assert products[0].stock == 0
    assert products[0].min_stock == 0

    get_settings.cache_clear()


def test_get_catalog_path_not_found(monkeypatch, tmp_path):
    """RF-07: si ni el archivo configurado ni el fallback existen, lanza FileNotFoundError."""
    import pytest

    from internal.config import get_settings
    from internal.services import sheets_service

    monkeypatch.setenv("CATALOG_FILE", str(tmp_path / "inexistente.csv"))
    monkeypatch.setattr(sheets_service, "FALLBACK_CATALOG_CSV", tmp_path / "tampoco_existe.csv")
    get_settings.cache_clear()

    with pytest.raises(FileNotFoundError):
        sheets_service.get_catalog_path()

    get_settings.cache_clear()

def test_product_admite_categoria_opcional():
    """RF-35: Product acepta un campo opcional category."""
    from decimal import Decimal

    from internal.schemas.catalog_schema import Product

    p1 = Product(sku="SKU-1", name="Shampoo X", price=Decimal("100"), stock=10, category="Shampoo")
    assert p1.category == "Shampoo"
    p2 = Product(sku="SKU-2", name="Crema Y", price=Decimal("200"), stock=5)
    assert p2.category is None


def test_get_catalog_carga_categoria():
    """RF-35: sheets_service carga el campo categoria desde el CSV."""
    from internal.services import sheets_service

    products = sheets_service.get_catalog()
    assert any(p.category == "Shampoo" for p in products)



CATALOGO_TEST = Path(__file__).resolve().parent.parent / "data_example" / "catalogo_test.csv"


def test_sin_catalog_file_usa_el_catalogo_de_test(monkeypatch, tmp_path):
    """CA-277, RF-162: sin CATALOG_FILE, o con una ruta que no existe, sale el catálogo de las evaluaciones."""
    from internal.config import get_settings
    from internal.services import sheets_service

    monkeypatch.delenv("CATALOG_FILE", raising=False)
    get_settings.cache_clear()
    assert sheets_service.get_catalog_path() == CATALOGO_TEST
    productos = sheets_service.get_catalog()
    assert len(productos) > 300
    assert {"KAPRIS", "NORDIKA", "LUMINE"} <= {p.brand for p in productos}

    monkeypatch.setenv("CATALOG_FILE", str(tmp_path / "no_esta.csv"))
    get_settings.cache_clear()
    assert sheets_service.get_catalog_path() == CATALOGO_TEST
    get_settings.cache_clear()


def test_describir_catalogo_csv_y_respaldo(monkeypatch, tmp_path):
    """CA-278, RF-163: el log de arranque dice qué catálogo se cargó, sin productos ni precios."""
    from internal.config import get_settings
    from internal.services import sheets_service

    custom_csv = tmp_path / "chico.csv"
    custom_csv.write_text(
        "sku,nombre,marca,presentacion,precio,stock,stock_minimo\n"
        "A-01,Shampoo Secreto,MarcaX,100 ml,1234.56,10,2\n"
        "A-02,Crema Secreta,marcax ,200 ml,999.00,5,1\n"
        "B-01,Gel Secreto,MarcaY,50 ml,10.00,3,1\n",
        encoding="utf-8",
    )
    monkeypatch.setenv("CATALOG_FILE", str(custom_csv))
    monkeypatch.setenv("VISION_MARCAS", "false")
    get_settings.cache_clear()
    linea = sheets_service.describe_catalog()
    assert str(custom_csv) in linea and "3 productos de 2 marcas" in linea
    assert "respaldo" not in linea and "VISION_MARCAS apagado" in linea
    assert not any(dato in linea for dato in ("Secret", "1234", "A-01"))

    monkeypatch.setenv("CATALOG_FILE", str(tmp_path / "no_esta.csv"))
    monkeypatch.delenv("VISION_MARCAS")
    get_settings.cache_clear()
    linea = sheets_service.describe_catalog()
    assert "data_example/catalogo_test.csv" in linea and "respaldo: no existe" in linea
    assert "12 marcas" in linea and "VISION_MARCAS activo" in linea
    get_settings.cache_clear()


def test_describir_catalogo_con_planilla_no_llama_a_google(monkeypatch, tmp_path):
    """CA-278: con Sheet 1 configurada, el log de arranque no llama a Google."""
    from internal.config import get_settings
    from internal.services import google_sheets_client, sheets_service

    def sin_google():
        raise AssertionError("describe_catalog no tiene que llamar a Google")

    monkeypatch.setattr(google_sheets_client, "get_client", sin_google)
    monkeypatch.setenv("CATALOG_SHEET_ID", "id-de-prueba")
    monkeypatch.setenv("GOOGLE_CREDENTIALS_FILE", str(tmp_path / "credenciales.json"))
    monkeypatch.setenv("CATALOG_WORKSHEET", "Catálogo")
    get_settings.cache_clear()
    assert sheets_service.describe_catalog() == "Catálogo: Sheet 1 (Catálogo); VISION_MARCAS activo"
    get_settings.cache_clear()


def test_los_catalogos_versionados_no_se_reescriben(tmp_path):
    """CA-136: el catálogo de prueba (`data_example/`) y el de los tests (`tests/`) son versionados; otro, no."""
    from internal.services import sheets_service

    assert sheets_service._is_versioned(CATALOGO_TEST)
    assert sheets_service._is_versioned(sheets_service.FALLBACK_CATALOG_CSV)
    assert sheets_service._is_versioned(Path(__file__).resolve().parent / "fixtures" / "catalogo_mini.csv")
    assert not sheets_service._is_versioned(tmp_path / "catalogo.csv")
