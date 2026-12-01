from fastapi import FastAPI , HTTPException , Depends
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from app.core.config import settings
from app.database.connection import engine , get_db
from app.models.agent import Agent
from app.schemas.agent import AgentCreate , AgentResponse
from sqlalchemy.orm import Session

app = FastAPI(title=settings.APP_NAME)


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

@app.post("/agents" , status_code=201)
def create_agent(agent_data : AgentCreate , db : Session = Depends(get_db)):
    new_agent = Agent(hostname = agent_data.hostname , status = agent_data.status)
    db.add(new_agent)
    db.commit()
    db.refresh(new_agent)

    return new_agent

@app.get("/agents/{agent_id}", response_model=AgentResponse)
def get_agent(agent_id: int, db: Session = Depends(get_db)):

    agent = db.query(Agent).filter(Agent.id == agent_id).first()
    if agent is None:
        raise HTTPException(status_code=404, detail="Agent not found")

    return agent
