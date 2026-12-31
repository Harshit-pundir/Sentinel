from fastapi.testclient import TestClient
from app.main import app
from app.core.security import create_access_token
import jwt
from datetime import datetime, timedelta, timezone
from app.core.config import settings
from app.models.refresh_token import RefreshToken
from app.core.security import hash_refresh_token
from conftest import TestingSessionLocal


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
    assert data["refresh_token"]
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

def test_token_user_not_found(setup_database):
    token = create_access_token(9999)

    response = client.get("/agents",headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 401
    assert response.json()["detail"] == "User not found"     


def test_token_missing_sub(setup_database):
    payload = {"exp" : datetime.now(timezone.utc)+ timedelta(settings.ACCESS_TOKEN_EXPIRE_MINUTES)}
    token = jwt.encode(payload,settings.SECRET_KEY , algorithm="HS256")
    response = client.get("/agents", headers = {"Authorization" :f"Bearer {token}"})   
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid token payload" 

def test_token_invalid_sub(setup_database):
    payload = {"sub" : "abc" , "exp" : datetime.now(timezone.utc)+ timedelta(settings.ACCESS_TOKEN_EXPIRE_MINUTES)}
    token = jwt.encode(payload,settings.SECRET_KEY , algorithm="HS256")
    response = client.get("/agents", headers = {"Authorization" :f"Bearer {token}"})   
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid token payload"     

def test_expired_token(setup_database):
    payload = {"sub" : "1" , "exp" : datetime.now(timezone.utc)-timedelta(settings.ACCESS_TOKEN_EXPIRE_MINUTES)}
    token = jwt.encode(payload,settings.SECRET_KEY , algorithm="HS256")
    response = client.get("/agents", headers = {"Authorization" :f"Bearer {token}"})   
    assert response.status_code == 403
    assert response.json()["detail"] == "Invalid or expired token"

def test_refresh_token_is_hashed_in_database(setup_database):
    user_data = {"email": "newuser@sentinel.com","password": "testpassword123"}
    client.post("/auth/register" , json = user_data)
    response = client.post("/auth/login" , json = user_data)
    data = response.json()
    raw_token = data["refresh_token"]
    user_id = data["user"]["id"]
    db = TestingSessionLocal()

    try:
        saved_token = db.query(RefreshToken).filter(RefreshToken.user_id == user_id).first()
        assert saved_token is not None
        assert saved_token.token_hash == hash_refresh_token(raw_token)
        assert saved_token.token_hash != raw_token

    finally:
        db.close()    


def test_refresh_token_success(setup_database):
    user_data = {"email": "newuser@sentinel.com","password": "testpassword123"}

    client.post("/auth/register", json=user_data)

    login_response = client.post("/auth/login", json=user_data)
    old_refresh_token = login_response.json()["refresh_token"]

    response = client.post("/auth/refresh",json={"refresh_token": old_refresh_token})

    assert response.status_code == 200
    data = response.json()
    assert data["access_token"]
    assert data["refresh_token"]
    assert data["refresh_token"] != old_refresh_token
    assert data["token_type"] == "bearer"
    
    db = TestingSessionLocal()
    try:
        old_saved_token = db.query(RefreshToken).filter(RefreshToken.token_hash == hash_refresh_token(old_refresh_token)).first()
        assert old_saved_token is not None
        assert old_saved_token.revoked_at is not None

        new_refresh_token = data["refresh_token"]

        new_saved_token = db.query(RefreshToken).filter(
            RefreshToken.token_hash == hash_refresh_token(new_refresh_token)
        ).first()

        assert new_saved_token is not None
        assert new_saved_token.revoked_at is None

    finally:
        db.close()           

def test_refresh_token_reuse(setup_database):
    user_data = {"email": "newuser@sentinel.com","password": "testpassword123"}

    client.post("/auth/register", json=user_data)

    login_response = client.post("/auth/login", json=user_data)
    old_refresh_token = login_response.json()["refresh_token"]

    first_response = client.post("/auth/refresh",json={"refresh_token": old_refresh_token})
    assert first_response.status_code == 200
    second_response = client.post( "/auth/refresh",json={"refresh_token": old_refresh_token})
    assert second_response.status_code == 401
    assert second_response.json()["detail"] == "Refresh token revoked"


def test_refresh_token_is_expired(setup_database):
    user_data = {"email": "newuser@sentinel.com","password": "testpassword123"}
    client.post("/auth/register", json=user_data)
    login_response = client.post("/auth/login", json=user_data)

    user_id = login_response.json()["user"]["id"]
    expired_raw_token = "expired-test-token"

    db = TestingSessionLocal()

    try:
        expired_token = RefreshToken(
            user_id=user_id,
            token_hash=hash_refresh_token(expired_raw_token),
            expires_at=datetime.now(timezone.utc) - timedelta(days=1)
        )

        db.add(expired_token)
        db.commit()

        response = client.post("/auth/refresh",json={"refresh_token": expired_raw_token})
        assert response.status_code == 401
        assert response.json()["detail"] == "Refresh token expired"

    finally:
        db.close()


def test_refresh_token_invalid(setup_database):
    response = client.post("/auth/refresh",json={"refresh_token": "invalid-random-token"})

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid refresh token"

def test_logout_success(setup_database):
    user_data = {"email": "newuser@sentinel.com","password": "testpassword123"}
    client.post("/auth/register", json=user_data)
    
    login_response = client.post("/auth/login" , json=user_data)
    refresh_token = login_response.json()["refresh_token"]
    logout_response = client.post("/auth/logout" , json = {"refresh_token" : refresh_token})
    assert logout_response.status_code == 200
    assert logout_response.json()["message"] == "Logout successful"

    db = TestingSessionLocal()
    try:
        saved_token = db.query(RefreshToken).filter(RefreshToken.token_hash == hash_refresh_token(refresh_token)).first()

        assert saved_token is not None
        assert saved_token.revoked_at is not None
    finally:
        db.close()    

def test_logout_invalid_token(setup_database):
    response = client.post(
        "/auth/logout",
        json={"refresh_token": "invalid-random-token"}
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid refresh token"

def test_logout_already_revoked_token(setup_database):
    user_data = {"email": "newuser@sentinel.com","password": "testpassword123"}
    client.post("/auth/register", json=user_data)

    login_response = client.post("/auth/login", json=user_data)
    refresh_token = login_response.json()["refresh_token"]

    first_response = client.post("/auth/logout",json={"refresh_token": refresh_token})
    assert first_response.status_code == 200
    second_response = client.post("/auth/logout",json={"refresh_token": refresh_token})

    assert second_response.status_code == 401
    assert second_response.json()["detail"] == "Refresh token already revoked"    