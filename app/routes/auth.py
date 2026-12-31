from fastapi import APIRouter , Depends , HTTPException , status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.user import User
from app.schemas.user import UserCreate , UserResponse ,UserLogin , LoginResponse , RefreshTokenRequest , RefreshTokenResponse , LogoutResponse
from app.core.security import hash_password , verify_password , create_access_token , create_refresh_token , hash_refresh_token , get_refresh_token_expiry
from datetime import datetime, timezone 
from app.models.refresh_token import RefreshToken


router = APIRouter()

@router.post("/register",response_model=UserResponse , status_code=status.HTTP_201_CREATED)
def register_user(user_data:UserCreate , db:Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if  existing_user:
        raise HTTPException(status_code = status.HTTP_409_CONFLICT , detail = "Email already registered")
    hashed_pass = hash_password(user_data.password)
    new_user = User(hashed_password = hashed_pass , email = user_data.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.post("/login" , response_model= LoginResponse , status_code= status.HTTP_200_OK)
def login_user(user_data : UserLogin , db : Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if not existing_user or not verify_password(user_data.password , existing_user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail = "Invalid email or password")
    access_token = create_access_token(existing_user.id)
    refresh_token = save_refresh_token(existing_user.id, db)
    return LoginResponse(message="Login Successful" ,  access_token=access_token,refresh_token=refresh_token, token_type="bearer",user = existing_user)

@router.post("/logout" , response_model= LogoutResponse , status_code= status.HTTP_200_OK)
def logout_user(refresh_token : RefreshTokenRequest , db : Session = Depends(get_db)):
    saved_token = db.query(RefreshToken).filter(RefreshToken.token_hash == hash_refresh_token(refresh_token.refresh_token)).first()
    
    if saved_token is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid refresh token")

    expires_at = saved_token.expires_at
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)
    
    if expires_at <= datetime.now(timezone.utc):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Refresh token expired")
    
    if saved_token.revoked_at is not None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Refresh token already revoked")
    
    saved_token.revoked_at = datetime.now(timezone.utc) 
    db.commit()
    return LogoutResponse(message = "Logout successful")

def save_refresh_token(user_id : int , db : Session ) -> str:
    raw_token = create_refresh_token()
    hashed_token = hash_refresh_token(raw_token)
    refresh_token = RefreshToken(user_id = user_id , token_hash = hashed_token , expires_at = get_refresh_token_expiry())
    db.add(refresh_token)
    db.commit()
    db.refresh(refresh_token)
    return raw_token

@router.post("/refresh" , response_model=RefreshTokenResponse)
def refresh_access_token(token_data : RefreshTokenRequest , db : Session = Depends(get_db)) :
    hashed_token = hash_refresh_token(token_data.refresh_token)
    saved_token = db.query(RefreshToken).filter(RefreshToken.token_hash == hashed_token).first()      
    if saved_token is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid refresh token")
    expires_at = saved_token.expires_at

    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)

    if expires_at <= datetime.now(timezone.utc):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Refresh token expired")

    if saved_token.revoked_at is not None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Refresh token revoked")

    user_id = saved_token.user_id
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User not found")

    new_access_token = create_access_token(user.id)
    saved_token.revoked_at = datetime.now(timezone.utc)
    new_refresh_token = save_refresh_token(user.id, db)
    return RefreshTokenResponse(access_token=new_access_token,refresh_token=new_refresh_token,token_type="bearer")