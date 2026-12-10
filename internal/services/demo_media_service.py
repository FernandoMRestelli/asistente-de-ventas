"""Validación acotada de adjuntos web; ningún binario se persiste o se descarga por URL."""

import base64
import binascii
import io
import os
import shutil
import subprocess
import tempfile
import warnings
import wave
from contextlib import contextmanager
from dataclasses import dataclass

from fastapi import HTTPException
from PIL import Image, ImageOps

from internal.config import get_settings
from internal.services import audio_service, vision_service

MAX_IMAGE_BYTES = 5 * 1024 * 1024
MAX_AUDIO_BYTES = 2 * 1024 * 1024
MAX_REQUEST_BYTES = 7 * 1024 * 1024
MAX_PIXELS = 12_000_000
MAX_SECONDS = 60
IMAGE_FORMATS = {"image/jpeg": "JPEG", "image/png": "PNG", "image/webp": "WEBP"}
AUDIO_TYPES = {"audio/ogg", "audio/mpeg", "audio/mp4", "audio/wav", "audio/webm", "audio/x-wav", "audio/x-m4a"}


def capabilities() -> dict:
    settings = get_settings()
    provider, key = audio_service._resolve_provider_and_key()
    return {
        "audio": bool(
            settings.audio_enabled
            and provider in audio_service.SUPPORTED_AUDIO_PROVIDERS
            and key
            and shutil.which("ffmpeg")
        ),
        "image": bool(
            settings.llm_vision_provider in vision_service.PROVEEDORES_API
            and settings.llm_vision_model
            and settings.llm_vision_api_key
        ),
        "max_audio_bytes": MAX_AUDIO_BYTES,
        "max_image_bytes": MAX_IMAGE_BYTES,
        "max_audio_seconds": MAX_SECONDS,
        "max_image_pixels": MAX_PIXELS,
    }


@dataclass(frozen=True)
class Attachment:
    kind: str
    mime: str
    data: bytes

    @classmethod
    def decode(cls, kind: str, mime: str, encoded: str):
        allowed = IMAGE_FORMATS if kind == "image" else AUDIO_TYPES
        if mime not in allowed:
            raise HTTPException(415, "Formato no admitido. Usá JPEG, PNG, WebP o un audio Ogg, MP3, M4A, WAV o WebM.")
        limit = MAX_IMAGE_BYTES if kind == "image" else MAX_AUDIO_BYTES
        if len(encoded) > 4 * ((limit + 2) // 3):
            raise HTTPException(413, "El adjunto supera el tamaño permitido.")
        try:
            data = base64.b64decode(encoded, validate=True)
        except (ValueError, binascii.Error):
            raise HTTPException(422, "El archivo no tiene una codificación válida.") from None
        if not data or len(data) > limit:
            raise HTTPException(413, "El archivo está vacío o supera el tamaño permitido.")
        return cls(kind, mime, data)

    def prepare(self) -> tuple[bytes, str, dict]:
        if not capabilities()[self.kind]:
            label = "audio" if self.kind == "audio" else "imágenes"
            raise HTTPException(
                503, f"La lectura de {label} no está configurada en esta demo. Podés escribir tu pedido."
            )
        if self.kind == "image":
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter("error", Image.DecompressionBombWarning)
                    with Image.open(io.BytesIO(self.data)) as original:
                        if original.format != IMAGE_FORMATS[self.mime] or getattr(original, "n_frames", 1) != 1:
                            raise ValueError("Formato incorrecto o imagen animada")
                        if original.width * original.height > MAX_PIXELS:
                            raise ValueError("Demasiados píxeles")
                        original.verify()
                    with Image.open(io.BytesIO(self.data)) as original:
                        image = ImageOps.exif_transpose(original).convert("RGB")
                        image.thumbnail((1600, 1600))
                        output = io.BytesIO()
                        # Copia sin EXIF, geolocalización ni nombre de archivo.
                        image.save(output, "JPEG", quality=90)
            except Exception:
                raise HTTPException(
                    422, "La imagen debe ser válida, sin animación y de hasta 12 megapíxeles."
                ) from None
            settings = get_settings()
            return (
                output.getvalue(),
                "image/jpeg",
                {
                    "kind": "image",
                    "provider": settings.llm_vision_provider,
                    "model": settings.llm_vision_model,
                    "input_tokens": None,
                    "output_tokens": None,
                    "status": "not_started",
                },
            )
        data, seconds = normalize_audio(self.data, self.mime)
        provider, model = audio_service.proveedor_y_modelo()
        return (
            data,
            "audio/wav",
            {
                "kind": "audio",
                "provider": provider,
                "model": model,
                "audio_seconds": seconds,
                "input_tokens": None,
                "output_tokens": None,
                "status": "not_started",
            },
        )


@contextmanager
def audio_input(data: bytes, mime: str):
    # MOV/M4A necesita seek cuando el índice está al final. Linux/Docker usa memoria anónima;
    # otros sistemas usan un temporal privado que se elimina incluso al fallar FFmpeg.
    if mime not in {"audio/mp4", "audio/x-m4a"}:
        yield ["-protocol_whitelist", "pipe", "-i", "pipe:0"], {"input": data}
    elif hasattr(os, "memfd_create"):
        fd = os.memfd_create("demo-audio", flags=0)
        try:
            with os.fdopen(fd, "wb", closefd=False) as stream:
                stream.write(data)
            os.lseek(fd, 0, os.SEEK_SET)
            yield (
                ["-protocol_whitelist", "file,pipe", "-f", "mov", "-enable_drefs", "0", "-i", f"/proc/self/fd/{fd}"],
                {"pass_fds": (fd,)},
            )
        finally:
            os.close(fd)
    else:
        with tempfile.TemporaryDirectory(prefix="demo-audio-") as folder:
            path = os.path.join(folder, "audio.m4a")
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(fd, "wb") as stream:
                stream.write(data)
            yield ["-protocol_whitelist", "file,pipe", "-f", "mov", "-enable_drefs", "0", "-i", path], {}


def normalize_audio(data: bytes, mime: str = "audio/wav") -> tuple[bytes, float]:
    """Decodifica hasta 61 s a PCM sin protocolos de red, con acceso seek acotado para M4A."""
    try:
        with audio_input(data, mime) as (source, options):
            result = subprocess.run(
                [
                    "ffmpeg",
                    "-nostdin",
                    "-hide_banner",
                    "-loglevel",
                    "error",
                    "-threads",
                    "1",
                    *source,
                    "-map",
                    "0:a:0",
                    "-vn",
                    "-threads",
                    "1",
                    "-ac",
                    "1",
                    "-ar",
                    "16000",
                    "-t",
                    "61",
                    "-f",
                    "s16le",
                    "pipe:1",
                ],
                **options,
                capture_output=True,
                timeout=15,
                check=True,
            )
    except FileNotFoundError:
        raise HTTPException(503, "El servidor necesita FFmpeg para habilitar los audios.") from None
    except (subprocess.SubprocessError, OSError):
        raise HTTPException(
            422, "No pudimos leer el audio. Probá con un archivo más corto en Ogg, MP3, M4A, WAV o WebM."
        ) from None
    seconds = len(result.stdout) / 32000
    if not seconds or seconds > MAX_SECONDS:
        raise HTTPException(422, "El audio debe durar entre un instante y 60 segundos.")
    output = io.BytesIO()
    with wave.open(output, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(16000)
        wav.writeframes(result.stdout)
    return output.getvalue(), round(seconds, 2)
