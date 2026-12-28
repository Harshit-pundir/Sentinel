from datetime import datetime
from sqlalchemy import String , DateTime , func
from sqlalchemy.orm import Mapped , mapped_column
from sqlalchemy import ForeignKey

from app.database.base import Base

class Agent(Base):
    __tablename__ = "agents"
    id : Mapped[int] = mapped_column(primary_key=True )
    hostname : Mapped[str] = mapped_column(String(255) ,nullable= False)
    status : Mapped[str] = mapped_column(String(20) , default= "offline" , nullable= False)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True) , server_default= func.now() , nullable= False)
    last_seen_at : Mapped[datetime | None] = mapped_column(DateTime(timezone=True) , nullable= True)
    user_id : Mapped[int|None] = mapped_column(ForeignKey("users.id") , nullable= True)