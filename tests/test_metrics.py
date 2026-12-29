from fastapi.testclient import TestClient
from app.core.dependencies import get_current_user
from app.main import app
from tests.test_agents import switch_user

client = TestClient(app)

def test_create_metric(authenticated_user):
    agent_response = client.post("/agents" , json = {"hostname" : "test-server" , "status" : "online"})
    agent_id = agent_response.json()["id"]
    metric_response = client.post("/metrics" , json = {"agent_id" : agent_id , "cpu_usage": 28.5 , "memory_usage":80.9 , "disk_usage" :90.5})
    assert metric_response.status_code == 201
    metric_response = metric_response.json()
    assert metric_response["agent_id"] == agent_id
    assert metric_response["cpu_usage"] == 28.5
    assert metric_response["memory_usage"] == 80.9
    assert metric_response["disk_usage"] == 90.5

def test_get_metrics(authenticated_user):
    agent_response = client.post("/agents" , json = {"hostname" : "test-server" , "status" : "online"})
    agent_id = agent_response.json()["id"]
    client.post("/metrics" , json = {"agent_id" : agent_id , "cpu_usage": 28.5 , "memory_usage":80.9 , "disk_usage" :90.5})
    client.post("/metrics", json={"agent_id": agent_id,"cpu_usage": 40.5,"memory_usage": 70.9,"disk_usage": 60.5})
    response = client.get("/metrics")
    assert response.status_code == 200
    response = response.json()
    assert len(response) == 2
    assert response[0]["agent_id"] == agent_id
    assert response[1]["agent_id"] == agent_id 


def test_get_agent_metrics(authenticated_user):
    agent_response = client.post("/agents", json={"hostname": "server-A", "status": "online"})
    agent_id = agent_response.json()["id"]
    second_agent_response = client.post("/agents", json={"hostname": "server-B", "status": "online"})
    second_agent_id = second_agent_response.json()["id"]
    client.post("/metrics", json={"agent_id": agent_id, "cpu_usage": 28.5, "memory_usage": 80.9, "disk_usage": 90.5})
    client.post("/metrics", json={"agent_id": agent_id, "cpu_usage": 40.5, "memory_usage": 70.9, "disk_usage": 60.5})
    client.post("/metrics", json={"agent_id": second_agent_id, "cpu_usage": 50.5, "memory_usage": 60.9, "disk_usage": 40.5})
    response = client.get(f"/agents/{agent_id}/metrics")
    assert response.status_code == 200
    response = response.json()
    assert len(response) == 2

    for metric in response:
        assert metric["agent_id"] == agent_id


def test_create_metric_invalid_cpu(authenticated_user):
    agent_response = client.post("/agents", json={"hostname": "test-server", "status": "online"})
    agent_id = agent_response.json()["id"]
    response = client.post("/metrics", json={"agent_id": agent_id, "cpu_usage": -1, "memory_usage": 80.9, "disk_usage": 90.5})
    assert response.status_code == 422        

def test_metric_ownership(test_user,second_user):
    switch_user(test_user)
    response = client.post("/agents" , json = {"hostname" : "server-A" , "status" : "online"})
    assert response.status_code == 201
    agent_id = response.json()["id"]
    response = client.post("/metrics",json={"agent_id": agent_id,"cpu_usage": 45.5,"memory_usage": 60.0,"disk_usage": 70.0})
    assert response.status_code == 201
    switch_user(second_user)
    response = client.get("/metrics")
    assert response.status_code == 200
    assert response.json() == []
    app.dependency_overrides.pop(get_current_user, None)