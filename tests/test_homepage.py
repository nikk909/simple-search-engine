from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_homepage_returns_200():
    response = client.get("/")
    assert response.status_code == 200


def test_homepage_contains_title():
    response = client.get("/")
    assert "Search Engine" in response.text
