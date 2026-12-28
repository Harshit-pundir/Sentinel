from fastapi import Depends , APIRouter
from app.models.user import User
from app.core.dependencies import get_current_user

router = APIRouter()

@router.get("/test-auth")
def test_auth(current_user : User = Depends(get_current_user)):
    return {"message" : "Authentication successful" , "user_id": current_user.id,"email": current_user.email}