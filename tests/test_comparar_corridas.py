"""Comparación de dos corridas de la evaluación (RF-124), con resultados armados a mano."""

import json

from internal import comparar_corridas, evaluar_agente

BASE = {"iteraciones": 1, "latencia_ms": 100, "tokens_entrada": 1000, "tokens_salida": 10}


def _corrida(resultados, *, conjunto="pedidos", **fila):
    filas = [{**BASE, **fila, "caso": caso, "resultado": r} for caso, r in resultados]
    return {
        "conjunto": conjunto, "grupo": "todos", "repeticiones": 1, "proveedor": "falso", "modelo": "m",
        "prompt_version": "x", "metricas": evaluar_agente._metricas(filas), "filas": filas,
    }  # fmt: skip


BIEN, MAL = "correcto", "incorrecto"


def test_casos_que_cambiaron():
    """CA-214: por tasa de acierto, con los que no cambiaron afuera."""
    a = _corrida([("x", BIEN), ("x", MAL), ("y", MAL), ("z", BIEN), ("solo-a", BIEN)])
    b = _corrida([("x", BIEN), ("x", BIEN), ("y", MAL), ("z", MAL)])
    assert comparar_corridas.cambios(a, b) == (["x: 1/2 → 2/2"], ["z: 1/1 → 0/1"])


def test_cuando_no_son_comparables():
    """CA-214: otro set, otros casos o casos sin evaluar no se comparan sin avisar."""
    a = _corrida([("x", BIEN)])
    assert comparar_corridas.comparables(a, _corrida([("x", MAL)])) == []
    motivos = comparar_corridas.comparables(a, _corrida([("y", "sin_evaluar")], conjunto="mensajes"))
    assert motivos == ["conjunto: pedidos y mensajes", "no corrieron los mismos casos", "B tiene casos sin evaluar"]


def test_intervalos_superpuestos():
    """CA-214: 3 de 5 contra 4 de 5 puede ser azar; 0 de 30 contra 30 de 30, no."""
    def metricas(bien, total):
        return _corrida([(str(i), BIEN if i < bien else MAL) for i in range(total)])["metricas"]

    assert comparar_corridas.se_superponen(metricas(3, 5), metricas(4, 5))
    assert not comparar_corridas.se_superponen(metricas(0, 30), metricas(30, 30))


def test_de_punta_a_punta(tmp_path, capsys):
    """CA-214: lee lo que escribe la evaluación, en cualquier orden."""
    a = _corrida([("x", BIEN)], lineas_esperadas=10, lineas_correctas=10, lineas_propuestas=10, llamadas_llm=4)
    b = _corrida([("x", MAL)], lineas_esperadas=10, lineas_correctas=8, lineas_propuestas=10, llamadas_llm=3)
    rutas = []
    for nombre, corrida in (("a", a), ("b", b)):
        rutas.append(tmp_path / f"{nombre}.json")
        rutas[-1].write_text(json.dumps(corrida), encoding="utf-8")
    a_path, b_path = map(str, rutas)

    assert comparar_corridas.main([a_path, b_path]) == comparar_corridas.main([b_path, a_path]) == 0
    salida = capsys.readouterr().out
    assert "Empeoran:\n  x: 1/1 → 0/1" in salida and "Mejoran:\n  x: 0/1 → 1/1" in salida
    assert "recall_lineas_pct" in salida
