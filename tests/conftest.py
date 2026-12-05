import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from fastapi.testclient import TestClient

from app.main import app
from app.database.connection import get_db
from app.database.base import Base

from app.models import Agent, Metric

test_engine = create_engine( "sqlite://",connect_args={"check_same_thread": False},poolclass=StaticPool)

TestingSessionLocal = sessionmaker(bind=test_engine,autoflush=False,autocommit=False)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture
def setup_database():
    Base.metadata.create_all(bind=test_engine)
    with test_engine.connect() as connection:
        result = connection.exec_driver_sql( "PRAGMA table_info(agents)")
        print(result.fetchall())
    yield
    Base.metadata.drop_all(bind=test_engine)
