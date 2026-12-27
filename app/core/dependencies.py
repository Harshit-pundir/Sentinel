from fastapi.security import HTTPBearer , HTTPAuthorizationCredentials
from fastapi import Depends , HTTPException , status
from sqlalchemy.orm import Session
import jwt

from app.database.connection import get_db
from app.models.user import User
from app.core.security import decode_access_token

security = HTTPBearer()

def get_current_user(credentials : HTTPAuthorizationCredentials = Depends(security) , db : Session = Depends(get_db)):
    token = credentials.credentials
    try:
        payload = decode_access_token(token)
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail="Invalid or expired token")
    try:
        user_id = int(payload.get("sub"))
    except (TypeError ,ValueError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail = "Invalid token payload")

    user = db.query(User).filter(User.id ==user_id).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail="User not found")
    return user
        