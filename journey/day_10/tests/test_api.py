
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_valid_model():
    payload = {
        "name": "model_v1",
        "accuracy": 0.95,
        "latency": 150
    }

    response = client.post("/evaluate", json=payload)

    assert response.status_code == 200
    assert response.json()["status"] == "PASSED"


def test_low_accuracy_model():
    payload = {
        "name": "model_v2",
        "accuracy": 0.75,
        "latency": 150
    }

    response = client.post("/evaluate", json=payload)

    assert response.status_code == 200
    assert response.json()["status"] == "FAILED"


def test_high_latency_model():
    payload = {
        "name": "model_v3",
        "accuracy": 0.95,
        "latency": 250
    }

    response = client.post("/evaluate", json=payload)

    assert response.status_code == 200
    assert response.json()["status"] == "FAILED"


def test_empty_model_name():
    payload = {
        "name": "",
        "accuracy": 0.95,
        "latency": 150
    }

    response = client.post("/evaluate", json=payload)

    assert response.status_code == 422


def test_invalid_accuracy():
    payload = {
        "name": "model_v4",
        "accuracy": 1.5,
        "latency": 150
    }

    response = client.post("/evaluate", json=payload)

    assert response.status_code == 422
