from app.database.base import Base
from datetime import datetime
from sqlalchemy import String , Boolean , DateTime , func
from sqlalchemy.orm import mapped_column , Mapped

class User(Base):
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(primary_key=True)
    email : Mapped[str] = mapped_column(String(255) , unique=True , nullable=False)
    hashed_password : Mapped[str] = mapped_column(String(255) , nullable= False)
    is_active : Mapped[bool] = mapped_column(Boolean , default= True , nullable= False)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True)  , server_default= func.now() , nullable= False)
