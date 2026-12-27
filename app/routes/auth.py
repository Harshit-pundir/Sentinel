from fastapi import APIRouter , Depends , HTTPException , status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.user import User
from app.schemas.user import UserCreate , UserResponse ,UserLogin , LoginResponse
from app.core.security import hash_password , verify_password , create_access_token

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

