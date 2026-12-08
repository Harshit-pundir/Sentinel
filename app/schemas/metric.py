from pydantic import BaseModel , ConfigDict
from datetime import datetime
class MetricCreate(BaseModel):
    agent_id : int
    cpu_usage : float
    memory_usage : float
    disk_usage : float


class MetricResponse(BaseModel):
    id: int
    agent_id: int
    cpu_usage: float
    memory_usage: float
    disk_usage: float
    recorded_at: datetime

    model_config = ConfigDict(from_attributes=True)