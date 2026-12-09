from pydantic import BaseModel , ConfigDict , Field
from datetime import datetime
class MetricCreate(BaseModel):
    agent_id : int
    cpu_usage : float = Field(ge = 0 , le = 100)
    memory_usage : float = Field(ge = 0 , le = 100)
    disk_usage : float = Field(ge = 0 , le = 100)


class MetricResponse(BaseModel):
    id: int
    agent_id: int
    cpu_usage: float 
    memory_usage: float
    disk_usage: float
    recorded_at: datetime

    model_config = ConfigDict(from_attributes=True)