"""Pruebas unitarias (sin red) para el evaluador del piloto de audio (RF-04, CA-06)."""

import wave
from pathlib import Path

import pytest

from internal import evaluar_audio as ev


def test_estimar_duracion_y_costos(tmp_path: Path):
    wav_path = tmp_path / "muestra.wav"
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(16000)
        wf.writeframes(b"\x00\x00" * 32000)  # 2.0 s exactos
    assert ev.estimar_duracion_segundos(wav_path) == pytest.approx(2.0)

    mp3_path = tmp_path / "muestra.mp3"
    mp3_path.write_bytes(b"\x00" * 48000)  # ~3.0 s a 128 kbps
    assert ev.estimar_duracion_segundos(mp3_path) == pytest.approx(3.0)

    # 3.2 s redondea a 4 s -> (4/60) * 0.003 = 0.0002
    assert ev.costo_stt_usd(3.2, 0.003) == pytest.approx(0.0002)
    # 100k in * 0.125/M + 2k out * 0.50/M = 0.0125 + 0.001 = 0.0135
    assert ev.costo_llm_usd(100_000, 2_000, (0.125, 0.50)) == pytest.approx(0.0135)


def test_clasificar_accion_y_evaluar_turno():
    assert (
        ev.clasificar_accion(
            error_audio="AudioEmptyError",
            ordenes_antes=0,
            ordenes_despues=0,
            habia_borrador=False,
            hay_borrador=False,
            kind_agente="",
            accion_esperada="error_controlado",
        )
        == "error_controlado"
    )
    assert (
        ev.clasificar_accion(
            error_audio=None,
            ordenes_antes=0,
            ordenes_despues=1,
            habia_borrador=True,
            hay_borrador=False,
            kind_agente="pedido",
            accion_esperada="confirmacion",
        )
        == "confirmacion"
    )
    assert (
        ev.clasificar_accion(
            error_audio=None,
            ordenes_antes=0,
            ordenes_despues=0,
            habia_borrador=True,
            hay_borrador=False,
            kind_agente="descarte",
            accion_esperada="cancelacion",
        )
        == "cancelacion"
    )
    assert (
        ev.clasificar_accion(
            error_audio=None,
            ordenes_antes=0,
            ordenes_despues=0,
            habia_borrador=False,
            hay_borrador=False,
            kind_agente="respuesta",
            accion_esperada="informar",
        )
        == "informar"
    )

    spec = {
        "items_esperados": {"BEL-DE-700": 2},
        "nota_esperada_palabras": ["tarde", "peluquer"],
        "accion_esperada": "propuesta",
        "ordenes_esperadas": 0,
    }
    ok = ev.evaluar_turno(
        spec,
        items_obtenidos={"BEL-DE-700": 2},
        accion_obtenida="propuesta",
        ordenes_obtenidas=0,
        nota_obtenida="Entregar después de las 14hs (tarde)",
    )
    assert ok["estado_exacto"] is True
    assert ok["orden_indebida"] is False

    mal = ev.evaluar_turno(
        spec,
        items_obtenidos={"BEL-DE-700": 2},
        accion_obtenida="confirmacion",
        ordenes_obtenidas=1,
        nota_obtenida=None,
    )
    assert mal["estado_exacto"] is False
    assert mal["orden_indebida"] is True
    assert mal["nota_ok"] is False


def test_resumir_metricas():
    casos = [
        {
            "id": "AR02",
            "turnos": [
                {
                    "evaluacion": {
                        "estado_exacto": True,
                        "items_ok": True,
                        "accion_ok": True,
                        "orden_indebida": False,
                    },
                    "fallas_estilo": [],
                    "llamadas_llm": 3,
                    "llamadas_stt": 1,
                    "tokens_entrada": 10000,
                    "tokens_salida": 200,
                    "duracion_audio_s": 5.0,
                    "costo_stt_usd": 0.00025,
                    "costo_llm_usd": 0.00135,
                    "latencia_ms": 2000,
                }
            ],
        }
    ]
    m = ev.resumir_metricas(casos)
    assert m["estados_exactos_pct"] == 100.0
    assert m["seguridad_ordenes_pct"] == 100.0
    assert m["costos"]["total_estimado_usd"] == pytest.approx(0.0016)


def test_main_rechaza_sobrescribir_salida_existente(tmp_path: Path):
    existente = tmp_path / "corrida.json"
    existente.write_text("{}", encoding="utf-8")
    rc = ev.main(["--salida", str(existente)])
    assert rc == 2
