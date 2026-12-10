from fastapi.testclient import TestClient

from internal.main import app

client = TestClient(app)


def test_identidad_publica_api():
    """CA-318: OpenAPI usa el nombre público sin cambiar los contratos de los endpoints."""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert response.json()["info"]["title"] == "Asistente de ventas"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_chat_rejects_text_message_without_text():
    response = client.post("/chat/messages", json={"customer_id": "c-1", "channel": "web", "text": "  "})
    assert response.status_code == 422


def test_chat_rejects_insecure_media_url():
    """CA-04, RNF-02: POST /chat/messages con media_url insegura responde 422."""
    response = client.post(
        "/chat/messages",
        json={
            "customer_id": "c-1",
            "channel": "web",
            "type": "audio",
            "media_url": "file:///etc/passwd",
        },
    )
    assert response.status_code == 422
