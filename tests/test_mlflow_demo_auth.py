"""Regresión del arranque real de MLflow: auth en Flask y ASGI, sin red ni LLM."""

import os
import subprocess
import sys
import textwrap
from pathlib import Path


def test_mlflow_demo_requiere_auth_en_flask_y_asgi(tmp_path):
    """CA-314 / RF-184: UI, API y recepción OTEL rechazan acceso anónimo e inválido."""
    dockerfile = (Path(__file__).resolve().parents[1] / "Dockerfile.mlflow").read_text()
    # Ejecutar el mismo arranque de la imagen en otro proceso aísla los globals de MLflow.
    env_block = dockerfile.split("ENV ", 1)[1].split("\n\n", 1)[0]
    env = {key: value for key, value in os.environ.items() if not key.startswith("MLFLOW_")}
    env.pop("_MLFLOW_SGI_NAME", None)
    for assignment in env_block.replace("\\\n", " ").split():
        key, value = assignment.split("=", 1)
        env[key] = value
    env.update(
        MLFLOW_BACKEND_STORE_URI=f"sqlite:///{tmp_path}/tracking.db",
        MLFLOW_DEFAULT_ARTIFACT_ROOT=str(tmp_path / "artifacts"),
        MLFLOW_AUTH_CONFIG_PATH=str(tmp_path / "auth.ini"),
        MLFLOW_FLASK_SERVER_SECRET_KEY="secret-sintetico-solo-para-tests",
        MLFLOW_DISABLE_AGENT_HINT="1",
    )
    (tmp_path / "auth.ini").write_text(
        textwrap.dedent("""\
        [mlflow]
        default_permission = READ
        database_uri = sqlite:///auth.db
        admin_username = docente-test
        admin_password = clave-sintetica-tests
        authorization_function = mlflow.server.auth:authenticate_request_basic_auth
    """)
    )
    startup = dockerfile.split("RUN cat <<'PY' > /mlflow/asgi_app.py\n", 1)[1].split("\nPY", 1)[0]
    startup = startup.replace("sqlite:////mlflow/mlflow.db", env["MLFLOW_BACKEND_STORE_URI"])
    checks = textwrap.dedent("""\
        from fastapi.testclient import TestClient
        from fastapi import FastAPI

        assert isinstance(app, FastAPI)
        payload = {"resourceSpans": [{"scopeSpans": [{"spans": [{
            "traceId": "12345678901234567890123456789012",
            "spanId": "1234567890123456",
            "name": "traza-sintetica",
            "startTimeUnixNano": "1796810000000000000",
            "endTimeUnixNano": "1796810001000000000",
        }]}]}]}
        with TestClient(app) as client:
            for auth in (None, ("docente-test", "incorrecta")):
                for path in ("/", "/api/2.0/mlflow/experiments/search"):
                    response = client.get(path, auth=auth)
                    assert response.status_code == 401, (path, response.status_code)
                response = client.post("/v1/traces", auth=auth, json=payload,
                    headers={"x-mlflow-experiment-id": "1"})
                assert response.status_code == 401, response.text
            auth = ("docente-test", "clave-sintetica-tests")
            assert client.get("/", auth=auth).status_code == 200
            response = client.post("/v1/traces", auth=auth, json=payload,
                headers={"x-mlflow-experiment-id": "1"})
            assert response.status_code == 200, response.text
    """)
    result = subprocess.run(
        [sys.executable, "-c", startup + "\n" + checks],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, result.stdout + result.stderr
