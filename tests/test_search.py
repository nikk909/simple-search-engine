from fastapi.testclient import TestClient

from app.database import Base, SessionLocal, engine
from app.main import app
from app.models import Document


client = TestClient(app)


def setup_test_data():
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        db.query(Document).delete()
        db.commit()

        docs = [
            Document(title="FastAPI tutorial", content="Learn FastAPI and SQLAlchemy"),
            Document(title="Python search engine", content="Build a simple search engine"),
            Document(title="Unrelated", content="Something else"),
        ]
        db.add_all(docs)
        db.commit()
    finally:
        db.close()


def test_search_returns_matching_results():
    setup_test_data()

    response = client.get("/search", params={"q": "FastAPI"})
    assert response.status_code == 200
    text = response.text
    assert "FastAPI tutorial" in text
    assert "Python search engine" not in text


def test_search_handles_no_results():
    setup_test_data()

    response = client.get("/search", params={"q": "no-such-keyword"})
    assert response.status_code == 200
    assert "No results found." in response.text
