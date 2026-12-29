from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app=app)

def test_register_user(setup_database):
    response = client.post("/auth/register", json = {"email" : "newuser@sentinel.com","password": "testpassword123"})
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "newuser@sentinel.com"
    assert data["is_active"] is True
    assert "id" in data
    assert "created_at" in data
    assert "password" not in data
    assert "hashed_password" not in data

def test_register_duplicate_email(setup_database):
    user_data = {"email" : "newuser@sentinel.com","password": "testpassword123"}
    first_response = client.post("/auth/register" , json = user_data)
    assert first_response.status_code == 201

    second_response = client.post("/auth/register" , json = user_data)
    assert second_response.status_code == 409


def test_login_user(setup_database):
    user_data = { "email": "newuser@sentinel.com","password": "testpassword123"}

    client.post("/auth/register", json=user_data)
    response = client.post("/auth/login", json=user_data)
    assert response.status_code == 200
    data = response.json()

    assert data["message"] == "Login Successful"
    assert data["access_token"]
    assert data["token_type"] == "bearer"
    assert data["user"]["email"] == user_data["email"]  

def test_login_wrong_password(setup_database):
    user_data = {"email": "newuser@sentinel.com","password": "testpassword123"}
    client.post("/auth/register", json=user_data)
    response = client.post("/auth/login", json={"email": "newuser@sentinel.com","password": "wrongpassword123"})

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"      

def test_login_unknown_email(setup_database):
    response = client.post("/auth/login", json={"email": "unknown@sentinel.com","password": "testpassword123"})

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"

def test_missing_token(setup_database):
    response = client.get("/agents")

    assert response.status_code == 401


def test_invalid_token(setup_database):
    response = client.get("/agents",headers={"Authorization": "Bearer invalidtoken"})

    assert response.status_code == 403
    assert response.json()["detail"] == "Invalid or expired token"    