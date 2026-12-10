from fastapi import APIRouter , Depends , HTTPException , status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.user import User
from app.schemas.user import UserCreate , UserResponse
from app.core.security import hash_password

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