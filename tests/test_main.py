from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_add_positive():
    response = client.get("/add?a=10&b=20")
    assert response.status_code == 200
    assert response.json() == {"result": 30}


def test_add_negative():
    response = client.get("/add?a=-10&b=20")
    assert response.status_code == 200
    assert response.json() == {"result": 10}


def test_invalid_input():
    response = client.get("/add?a=abc&b=20")
    assert response.status_code == 422


def test_missing_input():
    response = client.get("/add?a=10")
    assert response.status_code == 422