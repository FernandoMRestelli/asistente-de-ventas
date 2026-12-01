"""Lectura de imágenes con un modelo de Hugging Face cuantizado para MLX, en una Mac con Apple Silicon (RF-160).

Sirve para probar modelos más grandes que los que entran en memoria en bf16: Qwen3.5-9B en 4 bits ocupa unos 6 GB,
contra los 19 GB que necesita con `huggingface`. Mismo prompt y misma salida que `vision_local`; solo cambia cómo se
corre el modelo. Necesita `mlx-vlm`, que está en requirements-vision-local.txt (solo se instala en Mac).
"""

import tempfile
from functools import lru_cache
from pathlib import Path

from internal.services.vision_local import REPETITION_PENALTY, leer_con
from internal.services.vision_service import MAX_TOKENS_SALIDA

MODELO_POR_DEFECTO = "mlx-community/Qwen3.5-9B-4bit"


@lru_cache(maxsize=2)
def cargar(modelo: str):
    """Carga el modelo y su procesador una sola vez por proceso."""
    from mlx_vlm import load

    return load(modelo)


def generar(imagen: bytes, modelo: str, prompt: str) -> tuple[str, int, int]:
    """Corre el modelo con la imagen y el prompt. Devuelve el texto generado y los tokens de entrada y salida."""
    from mlx_vlm import generate
    from mlx_vlm.prompt_utils import apply_chat_template

    red, procesador = cargar(modelo)
    texto = apply_chat_template(procesador, red.config, prompt, num_images=1, enable_thinking=False)
    # mlx-vlm abre la imagen desde un archivo; la imagen ya viene achicada por preparar_imagen. Un directorio
    # temporal en vez de NamedTemporaryFile: en Windows ese archivo no se puede volver a abrir mientras está abierto.
    with tempfile.TemporaryDirectory() as carpeta:
        archivo = Path(carpeta) / "imagen.img"
        archivo.write_bytes(imagen)
        resultado = generate(
            red,
            procesador,
            texto,
            image=[str(archivo)],
            max_tokens=MAX_TOKENS_SALIDA,
            temperature=0.0,
            repetition_penalty=REPETITION_PENALTY,
            enable_thinking=False,
        )
    return resultado.text, resultado.prompt_tokens, resultado.generation_tokens


def leer(imagen: bytes, modelo: str = MODELO_POR_DEFECTO):
    return leer_con("mlx", lambda *args: generar(*args), imagen, modelo)
