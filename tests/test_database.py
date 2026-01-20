from sqlalchemy import inspect

from app.database import Base, SessionLocal, engine
from app.models import Document


def test_tables_created():
    Base.metadata.create_all(bind=engine)
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    assert "documents" in tables


def test_can_insert_and_query_document():
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        doc = Document(title="Test title", content="Test content")
        db.add(doc)
        db.commit()
        db.refresh(doc)

        stored = db.query(Document).filter_by(title="Test title").first()
        assert stored is not None
        assert stored.content == "Test content"
    finally:
        db.close()
