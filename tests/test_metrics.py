from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_metric(setup_database):
    agent_response = client.post("/agents" , json = {"hostname" : "test-server" , "status" : "online"})
    agent_id = agent_response.json()["id"]
    metric_response = client.post("/metrics" , json = {"agent_id" : agent_id , "cpu_usage": 28.5 , "memory_usage":80.9 , "disk_usage" :90.5})
    assert metric_response.status_code == 201
    metric_response = metric_response.json()
    assert metric_response["agent_id"] == agent_id
    assert metric_response["cpu_usage"] == 28.5
    assert metric_response["memory_usage"] == 80.9
    assert metric_response["disk_usage"] == 90.5

