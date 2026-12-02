from pydantic import BaseModel , ConfigDict

class AgentCreate(BaseModel):
    hostname : str
    status : str = "offline"

class AgentResponse(BaseModel):
    id : int
    hostname : str
    status : str

    model_config = ConfigDict(from_attributes=True)    

class AgentUpdate(BaseModel):
    hostname : str | None = None
    status : str  | None = None  