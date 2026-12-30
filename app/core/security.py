from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone 
import jwt
from app.core.config import settings
from typing import Any
import secrets
import hashlib

password_hash = PasswordHash.recommended()

def hash_password(password : str) -> str:
    return password_hash.hash(password)

def verify_password(password : str , hashed_password : str) -> bool:
    return password_hash.verify(password,hashed_password)

def create_access_token(user_id : int)-> str:
    expire = datetime.now(timezone.utc)+timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {"sub" : str(user_id) , "exp" : expire }
    token = jwt.encode(payload , settings.SECRET_KEY , algorithm="HS256")
    return token

def decode_access_token(token : str) -> dict[str , Any]:
    payload = jwt.decode(token , settings.SECRET_KEY , algorithms=["HS256"])
    return payload

def create_refresh_token() -> str:
    return secrets.token_urlsafe(32)

def hash_refresh_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()

def get_refresh_token_expiry() -> datetime:
    return datetime.now(timezone.utc) + timedelta(days=7)

