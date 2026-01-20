from fastapi.testclient import TestClient

from app.database import Base, SessionLocal, engine
from app.main import app
from app.models import Document


client = TestClient(app)


def setup_module(module):
    Base.metadata.create_all(bind=engine)


def clear_documents():
    db = SessionLocal()
    try:
        db.query(Document).delete()
        db.commit()
    finally:
        db.close()


def test_crawl_saves_document(monkeypatch):
    clear_documents()

    def fake_get(url, timeout=10):  # noqa: ARG001
        class FakeResponse:
            status_code = 200
            text = """<html><head><title>Test Page</title></head>
            <body><p>Hello world from web page</p></body></html>"""

            def raise_for_status(self):
                return None

        return FakeResponse()

    # Patch the requests.get used inside app.main
    monkeypatch.setattr("app.main.requests.get", fake_get)

    response = client.post("/crawl", data={"url": "http://example.com"})
    assert response.status_code == 200

    db = SessionLocal()
    try:
        docs = db.query(Document).all()
        assert len(docs) == 1
        assert docs[0].title == "Test Page"
        assert "Hello world from web page" in docs[0].content
    finally:
        db.close()
