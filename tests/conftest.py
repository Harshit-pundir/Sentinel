import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from fastapi.testclient import TestClient

from app.main import app
from app.database.connection import get_db
from app.database.base import Base

from app.models import Agent, Metric

from app.models.user import User
from app.core.dependencies import get_current_user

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
    yield
    Base.metadata.drop_all(bind=test_engine)

@pytest.fixture
def test_user(setup_database):
    db = TestingSessionLocal()
    try:
        user = User(email="test@sentinel.com",hashed_password="dummy_password")    
        db.add(user)
        db.commit()
        db.refresh(user)
        yield user

    finally:
        db.close()

@pytest.fixture
def second_user(test_user):
    db = TestingSessionLocal()
    try:
        user = User(email="second@sentinel.com",hashed_password="dummy_password")
        db.add(user)
        db.commit()
        db.refresh(user)
        yield user

    finally:
        db.close()

     
@pytest.fixture
def authenticated_user(test_user):
    app.dependency_overrides[get_current_user] = lambda:test_user
    yield test_user
    app.dependency_overrides.pop(get_current_user,None)        

