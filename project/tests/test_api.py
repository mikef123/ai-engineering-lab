from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_estimate_ok(monkeypatch):
    def fake_generate(transcription: str) -> str:
        return "## Estimación de prueba"

    monkeypatch.setattr("app.routers.estimations.generate_estimation", fake_generate)

    response = client.post("/api/v1/estimate", json={"transcription": "landing page con CRM"})

    assert response.status_code == 200
    body = response.json()
    assert body["estimation"] == "## Estimación de prueba"
    assert "model" in body
    assert "provider" in body


def test_estimate_rejects_empty_body():
    response = client.post("/api/v1/estimate", json={})
    assert response.status_code == 422