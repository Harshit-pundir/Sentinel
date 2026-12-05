from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_agent(setup_database):
    response = client.post("/agents" , json = {"hostname" : "test-server" , "status" : "online"})
    assert response.status_code == 201
    data = response.json()
    assert data["hostname"] == "test-server"
    assert data["status"] == "online"

def test_get_agents(setup_database):
    create_response = client.post("/agents",json={"hostname": "test-server", "status": "online"})

    assert create_response.status_code == 201
    created_agent = create_response.json()
    response = client.get("/agents")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["id"] == created_agent["id"]
    assert data[0]["hostname"] == "test-server"
    assert data[0]["status"] == "online"