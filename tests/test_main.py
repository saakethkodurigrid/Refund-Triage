from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
SAMPLE = {"order_id": "ORD-1001", "amount": 120.0, "currency": "USD", "reason": "damaged"}


def test_triage():
    r = client.post("/triage", json=SAMPLE)
    assert r.status_code == 200
