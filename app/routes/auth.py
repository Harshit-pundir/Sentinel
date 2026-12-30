from fastapi import APIRouter , Depends , HTTPException , status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.user import User
from app.schemas.user import UserCreate , UserResponse ,UserLogin , LoginResponse
from app.core.security import hash_password , verify_password , create_access_token , create_refresh_token , hash_refresh_token , get_refresh_token_expiry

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
    return LoginResponse(message="Login Successful" ,  access_token=access_token,token_type="bearer",user = existing_user)

def save_refresh_token(user_id : int , db : Session = Depends(get_db)) -> str:
    raw_token = create_refresh_token()
    hashed_token = hash_refresh_token(raw_token)
    refresh_token = RefreshToken(user_id = user_id , token_hash = hashed_token , expires_at = get_refresh_token_expiry())
    db.add(refresh_token)
    db.commit()
    db.refresh(refresh_token)
    return raw_token


