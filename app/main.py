from fastapi import FastAPI , HTTPException , Depends , Response , status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from app.core.config import settings
from app.database.connection import engine , get_db
from app.models.agent import Agent
from app.schemas.agent import AgentCreate , AgentResponse ,AgentUpdate
from sqlalchemy.orm import Session
from app.schemas.metric import MetricCreate, MetricResponse
from app.models.metric import Metric
from app.routes.auth import router as auth_router
from app.routes.agent import router as agent_router
from app.core.dependencies import get_current_user
from app.models.user import User
from app.core.redis import set_metrics_cache, get_metrics_cache , delete_metrics_cache , rate_limit

app = FastAPI(title=settings.APP_NAME)
app.include_router(auth_router,prefix="/auth" , tags=["Authentication"])
app.include_router(agent_router, prefix="/agents", tags=["Agents"])

@app.get("/health/live")
def live():
    return {
        "status" : "ok" , 
        "message":f"{settings.APP_NAME} is running"
    }

@app.get("/health/ready")
def ready():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status" :"ok",
            "database" : "connected"
        }
    except SQLAlchemyError:
        raise HTTPException(status_code=503,detail="Database Unavailable")    

@app.post("/agents" , status_code=status.HTTP_201_CREATED)
def create_agent(agent_data : AgentCreate , current_user: User = Depends(get_current_user)  , db : Session = Depends(get_db)):
    new_agent = Agent(hostname = agent_data.hostname , status = agent_data.status , user_id=current_user.id)
    db.add(new_agent)
    db.commit()
    db.refresh(new_agent)

    return new_agent

@app.get("/agents", response_model=list[AgentResponse])
def get_agents(current_user : User = Depends(get_current_user) , db: Session = Depends(get_db)):
    agents = db.query(Agent).filter(Agent.user_id == current_user.id).all()
    return agents

@app.get("/agents/{agent_id}", response_model=AgentResponse)
def get_agent(agent_id: int, current_user: User = Depends(get_current_user) , db: Session = Depends(get_db)):

    agent = db.query(Agent).filter(Agent.id == agent_id , current_user.id == Agent.user_id).first()
    if agent is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Agent not found")

    return agent

@app.patch("/agents/{agent_id}" , response_model = AgentResponse)
def update_agent(agent_id : int , agent_data : AgentUpdate , current_user: User = Depends(get_current_user) , db : Session = Depends(get_db)):

    agent = db.query(Agent).filter(Agent.id == agent_id, current_user.id == Agent.user_id).first()    
    if agent is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Agent not found")

    if agent_data.hostname is not None:
        agent.hostname = agent_data.hostname

    if agent_data.status is not None:
        agent.status = agent_data.status

    db.commit()
    db.refresh(agent)

    return agent   


@app.delete("/agents/{agent_id}")
def delete_agent(agent_id : int ,current_user: User = Depends(get_current_user) ,  db : Session = Depends(get_db)):
    agent = db.query(Agent).filter(Agent.id == agent_id , current_user.id == Agent.user_id).first() 
    if agent is None :
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND , detail = "Agent not found")

    db.delete(agent)
    db.commit()   

    return Response(status_code = status.HTTP_202_ACCEPTED)
   
@app.post("/metrics" , status_code=status.HTTP_201_CREATED , response_model= MetricResponse)
def create_metric(metric_data : MetricCreate ,current_user: User = Depends(get_current_user) ,  db : Session = Depends(get_db)):
    agent = db.query(Agent).filter(Agent.id == metric_data.agent_id, Agent.user_id == current_user.id).first()
    if agent is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail = "Agent not found")

    if not rate_limit(agent.id):
        raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS,detail="Rate limit exceeded. Try again later.")
    new_metric = Metric(agent_id = metric_data.agent_id ,cpu_usage =  metric_data.cpu_usage , memory_usage = metric_data.memory_usage , disk_usage = metric_data.disk_usage)

    db.add(new_metric)
    db.commit()
    db.refresh(new_metric)
    delete_metrics_cache(metric_data.agent_id)

    return new_metric

@app.get("/metrics" , response_model= list[MetricResponse])
def get_metric(current_user: User = Depends(get_current_user) , db : Session = Depends(get_db)):
    metrics = db.query(Metric).join(Agent,Metric.agent_id == Agent.id).filter(Agent.user_id == current_user.id).all()
    return metrics

@app.get("/agents/{agent_id}/metrics", response_model=list[MetricResponse])
def get_agent_metric(agent_id: int, current_user: User = Depends(get_current_user) , db: Session = Depends(get_db)):
    agent = db.query(Agent).filter(Agent.id == agent_id , Agent.user_id == current_user.id).first()
    if agent is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Agent not found")
    cached_data = get_metrics_cache(agent_id)
    if cached_data is not None:
        return cached_data
    
    response = db.query(Metric).filter(Metric.agent_id == agent_id).all()
    metrics_data = []
    for metric in response:
        metric = MetricResponse.model_validate(metric)
        metrics_data.append(metric.model_dump(mode="json"))

    set_metrics_cache(agent_id, metrics_data)
    return metrics_data
