"""Pruebas unitarias (sin red) para los casos congelados y el generador de audios del piloto (RF-04, CA-06)."""

import csv
import json
import wave
from pathlib import Path

import httpx
import pytest

from internal import generar_audios_piloto as gen

CASOS_PATH = Path("data_example/benchmark_audio/casos.json")
CATALOGO_PATH = Path("data_example/catalogo_test.csv")


def _cargar_catalogo() -> dict[str, dict]:
    with CATALOGO_PATH.open(encoding="utf-8", newline="") as fh:
        return {row["sku"]: row for row in csv.DictReader(fh)}


def test_casos_piloto_audio_integridad_y_skus_validos():
    """CA-06: todos los SKUs esperados en casos.json existen en catalogo_test.csv y cubren AR02–AR10."""
    datos = gen.cargar_casos(CASOS_PATH)
    catalogo = _cargar_catalogo()

    ids = [c["id"] for c in datos["casos"]]
    assert ids == [f"AR{i:02d}" for i in range(2, 11)]

    perfiles_definidos = set(datos["voces_perfiles"])
    perfiles_usados = {c["voz_perfil"] for c in datos["casos"]}
    assert perfiles_usados.issubset(perfiles_definidos)
    assert len(perfiles_usados) >= 4, "El piloto debe rotar múltiples voces"

    total_chars = 0
    for caso in datos["casos"]:
        numeros = [t["numero"] for t in caso["turnos"]]
        assert numeros == list(range(1, len(numeros) + 1))
        for turno in caso["turnos"]:
            tipo = turno["tipo_audio"]
            assert tipo in {"tts", "tts_con_ruido", "silencio"}
            if tipo != "silencio":
                assert turno["guion"].strip()
                total_chars += len(turno["guion"])
            for sku, cantidad in turno["items_esperados"].items():
                assert sku in catalogo, f"SKU {sku} en {caso['id']} t{turno['numero']} no existe en catalogo_test.csv"
                assert int(catalogo[sku]["stock"]) >= cantidad
                assert cantidad > 0

    # Debe entrar cómodo en el free tier mensual de ElevenLabs (10.000 créditos)
    assert total_chars < 3500

    # Cobertura de todas las marcas del catálogo de prueba
    marcas_catalogo = {row["marca"] for row in catalogo.values()}
    marcas_usadas = {
        catalogo[sku]["marca"]
        for caso in datos["casos"]
        for turno in caso["turnos"]
        for sku in turno["items_esperados"]
    }
    assert marcas_usadas == marcas_catalogo


def test_filtrar_casos_y_error_desconocido():
    datos = gen.cargar_casos(CASOS_PATH)
    sub = gen.filtrar_casos(datos["casos"], "ar02, AR10")
    assert [c["id"] for c in sub] == ["AR02", "AR10"]

    with pytest.raises(gen.GeneracionAudioError, match="AR99"):
        gen.filtrar_casos(datos["casos"], "AR99")


def test_resolver_mapa_voces_combina_json_y_cli(tmp_path: Path):
    archivo = tmp_path / "voces.json"
    archivo.write_text(json.dumps({"voz_1": "id_uno", "voz_2": "id_dos"}), encoding="utf-8")

    mapa = gen.resolver_mapa_voces(archivo, ["voz_2=id_override", "voz_3=id_tres"])
    assert mapa == {"voz_1": "id_uno", "voz_2": "id_override", "voz_3": "id_tres"}

    with pytest.raises(gen.GeneracionAudioError):
        gen.resolver_mapa_voces(None, ["mal_formato"])


def test_generar_wav_silencio_crea_archivo_valido(tmp_path: Path):
    destino = tmp_path / "AR10_t1.wav"
    tam = gen.generar_wav_silencio(destino, duracion_segundos=1.5, sample_rate=16000)
    assert tam > 0
    with wave.open(str(destino), "rb") as wf:
        assert wf.getnchannels() == 1
        assert wf.getsampwidth() == 2
        assert wf.getframerate() == 16000
        assert wf.getnframes() == 24000


def test_ejecutar_generacion_cache_y_sin_fuga_de_clave(tmp_path: Path):
    datos = gen.cargar_casos(CASOS_PATH)
    casos = gen.filtrar_casos(datos["casos"], "AR10")
    mapa = {"voz_1": "voice-arg-1"}
    llamadas: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        llamadas.append(request)
        assert request.headers["xi-api-key"] == "sk-ficticia-no-filtrar"
        return httpx.Response(200, content=b"ID3-fake-mp3-bytes")

    client = httpx.Client(transport=httpx.MockTransport(handler))
    try:
        tareas = gen.planificar_generacion(casos, tmp_path, mapa)
        resumen = gen.ejecutar_generacion(
            tareas, tmp_path, api_key="sk-ficticia-no-filtrar", http_client=client
        )
        # AR10 tiene 1 turno silencio (local) + 2 turnos TTS
        assert resumen["generados"] == 3
        assert resumen["omitidos_cache"] == 0
        assert len(llamadas) == 2
        assert (tmp_path / "AR10_t1.wav").exists()
        assert (tmp_path / "AR10_t2.mp3").exists()
        assert (tmp_path / "AR10_t3.mp3").exists()

        manifiesto_txt = (tmp_path / "manifiesto.json").read_text(encoding="utf-8")
        assert "sk-ficticia-no-filtrar" not in manifiesto_txt

        # Segunda pasada sin --forzar: debe reutilizar caché y no hacer llamadas HTTP
        tareas_2 = gen.planificar_generacion(casos, tmp_path, mapa)
        resumen_2 = gen.ejecutar_generacion(
            tareas_2, tmp_path, api_key="sk-ficticia-no-filtrar", http_client=client
        )
        assert resumen_2["generados"] == 0
        assert resumen_2["omitidos_cache"] == 3
        assert len(llamadas) == 2
    finally:
        client.close()


def test_ejecutar_generacion_corta_por_tope_caracteres_y_voz_faltante(tmp_path: Path):
    datos = gen.cargar_casos(CASOS_PATH)
    casos = gen.filtrar_casos(datos["casos"], "AR02")

    # Tope excedido antes de llamar red
    tareas = gen.planificar_generacion(casos, tmp_path, {"voz_1": "v1"})
    with pytest.raises(gen.GeneracionAudioError, match="max-caracteres"):
        gen.ejecutar_generacion(tareas, tmp_path, api_key="k", max_caracteres=10)

    # Falta voice_id para voz_1
    tareas_sin_voz = gen.planificar_generacion(casos, tmp_path, {})
    with pytest.raises(gen.GeneracionAudioError, match="voz_1"):
        gen.ejecutar_generacion(tareas_sin_voz, tmp_path, api_key="k")


def test_listar_voces_elevenlabs_ok_y_error_sin_clave():
    def handler(request: httpx.Request) -> httpx.Response:
        if request.headers.get("xi-api-key") == "bad-key":
            return httpx.Response(401, json={"detail": "unauthorized"})
        return httpx.Response(
            200,
            json={
                "voices": [
                    {
                        "voice_id": "abc123",
                        "name": "Camila AR",
                        "category": "cloned",
                        "labels": {"accent": "argentinian"},
                    }
                ]
            },
        )

    client = httpx.Client(transport=httpx.MockTransport(handler))
    try:
        voces = gen.listar_voces_elevenlabs("good-key", http_client=client)
        assert voces == [
            {
                "voice_id": "abc123",
                "name": "Camila AR",
                "category": "cloned",
                "labels": {"accent": "argentinian"},
            }
        ]
        with pytest.raises(gen.GeneracionAudioError, match="401") as exc_info:
            gen.listar_voces_elevenlabs("bad-key", http_client=client)
        assert "bad-key" not in str(exc_info.value)
    finally:
        client.close()
