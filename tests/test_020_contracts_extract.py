from app.main import app
from fastapi.testclient import TestClient


def test_extract_text():
    client = TestClient(app)
    r = client.post(
        "/v1/extract",
        data={"text": "Kaufvertrag zwischen Ali und Sara, 12.500,00 € am 01.02.2024."},
    )
    assert r.status_code == 200
    j = r.json()
    assert "entities" in j
