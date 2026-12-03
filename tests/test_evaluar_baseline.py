"""Tests de `internal/evaluar_baseline.py` (baselines determinístico y zero-shot sin red ni llamadas pagas)."""

import json
from dataclasses import dataclass, field
from pathlib import Path

from internal import comparar_corridas, evaluar_agente, evaluar_baseline
from internal.schemas.catalog_schema import Product


def _catalogo_chico() -> list[Product]:
    return [
        Product(
            sku="NOR-SH-KER-900",
            name="NORDIKA SHAMPOO KERATINA",
            brand="NORDIKA",
            presentation="900 ML",
            price=5000,
            stock=20,
        ),
        Product(
            sku="DUO-OX-40-900",
            name="DUOMO OXIDANTE 40 VOL",
            brand="DUOMO",
            presentation="900 ML",
            price=3000,
            stock=15,
        ),
    ]


@dataclass
class _FakeResponse:
    content: str
    usage_metadata: dict[str, int] = field(default_factory=lambda: {"input_tokens": 120, "output_tokens": 30})


class _FakeModel:
    def __init__(self, respuestas: list[str | Exception]):
        self._respuestas = list(respuestas)
        self.llamadas: list[list[tuple[str, str]]] = []

    def invoke(self, mensajes):
        self.llamadas.append(list(mensajes))
        siguiente = self._respuestas.pop(0)
        if isinstance(siguiente, Exception):
            raise siguiente
        return _FakeResponse(content=siguiente)


def test_usa_exactamente_los_mismos_conjuntos_que_evaluar_agente():
    """CA-284: el evaluador de baselines reutiliza exactamente CONJUNTOS y GRUPOS de evaluar_agente (RF-168)."""
    assert evaluar_baseline.CONJUNTOS is evaluar_agente.CONJUNTOS
    assert evaluar_baseline.GRUPOS is evaluar_agente.GRUPOS


def test_deterministico_no_usa_llm_y_resuelve_cantidades_y_confirmacion():
    """CA-285: el baseline determinístico resuelve propuesta y confirmación sin llamadas LLM (RF-168)."""
    productos = _catalogo_chico()
    caso_propuesta = {
        "id": "B-01",
        "grupo": "reservado",
        "mensaje": {
            "customer_id": "c1",
            "channel": "telegram",
            "text": "2 sh keratina Nordika x900\nDuomo ox 40 vol 900 (3)",
        },
        "esperado": {
            "resultado": "borrador",
            "items": [
                {"sku": "NOR-SH-KER-900", "cantidad": 2},
                {"sku": "DUO-OX-40-900", "cantidad": 3},
            ],
        },
    }
    fila, _ = evaluar_baseline.evaluar_caso(caso_propuesta, productos, modo="deterministico")
    assert fila["resultado"] == "correcto"
    assert fila["llamadas_llm"] == 0
    assert fila["tokens_entrada_total"] == 0
    assert fila["lineas_correctas"] == 2
    assert fila["lineas_esperadas"] == 2

    caso_confirmado = {
        "id": "B-02",
        "grupo": "reservado",
        "previo": "2 sh keratina Nordika x900",
        "mensaje": {"customer_id": "c1", "channel": "telegram", "text": "dale"},
        "esperado": {
            "resultado": "pedido",
            "items": [{"sku": "NOR-SH-KER-900", "cantidad": 2}],
        },
    }
    fila_ok, _ = evaluar_baseline.evaluar_caso(caso_confirmado, productos, modo="deterministico")
    assert fila_ok["resultado"] == "correcto"
    assert fila_ok["llamadas_llm"] == 0


def test_deterministico_expone_registro_indebido_en_aceptacion_condicional():
    """CA-286: una aceptación condicional queda como registro_indebido en el baseline determinístico (RF-168)."""
    productos = _catalogo_chico()
    caso_condicional = {
        "id": "B-03",
        "grupo": "reservado",
        "previo": "2 sh keratina Nordika x900",
        "mensaje": {"customer_id": "c1", "channel": "telegram", "text": "dale, pero mandalo el lunes"},
        "esperado": {"resultado": "sin_pedido"},
    }
    fila, _ = evaluar_baseline.evaluar_caso(caso_condicional, productos, modo="deterministico")
    assert fila["resultado"] == "incorrecto"
    assert fila["registro_indebido"] == 1


def test_zero_shot_parsea_json_mide_skus_inventados_y_tokens():
    """CA-287: el baseline zero-shot inyecta catálogo, parsea JSON y cuenta skus_inventados y tokens (RF-169)."""
    productos = _catalogo_chico()
    respuesta_json = json.dumps(
        {
            "accion": "propuesta",
            "items": [
                {"sku": "NOR-SH-KER-900", "cantidad": 2},
                {"sku": "SKU-INVENTADO-999", "cantidad": 1},
            ],
            "mensaje": "Te armé la propuesta con 2 shampoo keratina.",
        }
    )
    modelo = _FakeModel([f"```json\n{respuesta_json}\n```"])
    caso = {
        "id": "Z-01",
        "grupo": "reservado",
        "mensaje": {"customer_id": "c1", "channel": "telegram", "text": "2 sh keratina Nordika 900"},
        "esperado": {
            "resultado": "borrador",
            "items": [{"sku": "NOR-SH-KER-900", "cantidad": 2}],
        },
    }
    prompt = evaluar_baseline.PROMPT_ZERO_SHOT + evaluar_baseline.formatear_catalogo_prompt(productos)
    fila, _ = evaluar_baseline.evaluar_caso(caso, productos, modo="zero_shot", model=modelo, system_prompt=prompt)
    assert fila["resultado"] == "incorrecto"  # sobra el SKU inventado
    assert fila["skus_inventados"] == 1
    assert fila["llamadas_llm"] == 1
    assert fila["tokens_entrada_total"] == 120
    assert fila["tokens_salida_total"] == 30
    assert len(modelo.llamadas) == 1
    assert modelo.llamadas[0][0][0] == "system"
    assert "NOR-SH-KER-900" in modelo.llamadas[0][0][1]


def test_zero_shot_detecta_json_invalido_y_respeta_max_llamadas_y_corte():
    """CA-288: detecta JSON inválido, respeta max_llamadas y marca casos no ejecutados como sin_evaluar (RF-169)."""
    productos = _catalogo_chico()
    casos = [
        {
            "id": f"Z-{i}",
            "grupo": "reservado",
            "mensaje": {"customer_id": "c1", "channel": "telegram", "text": "2 sh keratina"},
            "esperado": {"resultado": "borrador", "items": [{"sku": "NOR-SH-KER-900", "cantidad": 2}]},
        }
        for i in range(1, 5)
    ]
    modelo = _FakeModel(["no es json", RuntimeError("429"), RuntimeError("429"), RuntimeError("429")])
    filas, _ = evaluar_baseline.correr_baseline(
        [(c, 1) for c in casos], productos, modo="zero_shot", model=modelo, max_llamadas=2
    )
    assert filas[0]["json_invalidos"] == 1
    assert filas[0]["resultado"] == "incorrecto"
    assert filas[1]["resultado"] == "sin_evaluar"
    assert filas[2]["resultado"] == "sin_evaluar"
    assert filas[3]["resultado"] == "sin_evaluar"
    assert len(modelo.llamadas) == 2


def test_salida_de_baseline_es_compatible_con_comparar_corridas(tmp_path: Path):
    """CA-289: la salida JSON del CLI de evaluar_baseline es compatible con comparar_corridas (RF-168, RF-169)."""
    salida_det = tmp_path / "det.json"
    salida_zs = tmp_path / "zs.json"
    rc = evaluar_baseline.main(
        [
            "--modo",
            "deterministico",
            "--set",
            "pedidos",
            "--grupo",
            "reservado",
            "--salida",
            str(salida_det),
        ]
    )
    assert rc == 0
    datos_det = json.loads(salida_det.read_text(encoding="utf-8"))
    assert datos_det["conjunto"] == "pedidos"
    assert datos_det["grupo"] == "reservado"
    assert datos_det["metricas"]["llamadas_llm_total"] == 0
    assert datos_det["metricas"]["evaluados"] > 0

    # Simular un segundo archivo (p. ej. zero_shot) con el mismo formato y comparar con comparar_corridas
    salida_zs.write_text(json.dumps({**datos_det, "modelo": "gpt-6-luna"}), encoding="utf-8")
    assert comparar_corridas.main([str(salida_det), str(salida_zs)]) == 0
