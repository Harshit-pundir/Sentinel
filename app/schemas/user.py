from pydantic import BaseModel , ConfigDict , Field
from datetime import datetime

class UserCreate(BaseModel):
    email : str
    password : str

class UserLogin(BaseModel):
    email: str
    password: str    

class UserResponse(BaseModel):
    id : int
    email : str
    is_active : bool
    created_at : datetime    

    model_config = ConfigDict(from_attributes=True)

class LoginResponse(BaseModel):
    message : str
    access_token : str
    refresh_token: str
    token_type : str
    user : UserResponse    

class LogoutResponse(BaseModel):
    message : str
    
class RefreshTokenRequest(BaseModel):
    refresh_token: str    

class RefreshTokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str    