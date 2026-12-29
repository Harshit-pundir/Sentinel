from fastapi.testclient import TestClient
from app.core.dependencies import get_current_user
from app.main import app

client = TestClient(app)

def test_create_agent(authenticated_user):
    response = client.post("/agents" , json = {"hostname" : "test-server" , "status" : "online"})
    assert response.status_code == 201
    data = response.json()
    assert data["hostname"] == "test-server"
    assert data["status"] == "online"

def test_get_agents(authenticated_user):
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

def test_get_agents_by_id(authenticated_user):
    create_response = client.post("/agents" , json={"hostname": "test-server", "status": "online"})    
    create_agent = create_response.json()
    agent_id = create_agent["id"]

    response = client.get(f"/agents/{agent_id}")
    assert response.status_code == 200
    response = response.json()

    assert response["id"] == agent_id
    assert response["hostname"] == "test-server"
    assert response["status"] == "online"


def test_get_agent_not_found(authenticated_user):
    response = client.get("/agents/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Agent not found"


def test_update_agent(authenticated_user):
    create_response = client.post("/agents"  , json={"hostname": "test-server", "status": "online"})

    create_agent = create_response.json()
    agent_id = create_agent["id"]
    response = client.patch(f"/agents/{agent_id}", json = {"hostname" :"new_server"})
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == agent_id
    assert data["hostname"] == "new_server"
    assert data["status"] == "online"


def test_update_agent_not_found(authenticated_user):
    response = client.patch("/agents/999" , json={"hostname": "new-server"})
    assert response.status_code == 404
    assert response.json()["detail"] == "Agent not found" 


def test_delete_agent(authenticated_user):
    create_response = client.post("/agents"  , json={"hostname": "test-server", "status": "online"})
    create_agent = create_response.json()
    agent_id = create_agent["id"]
    response = client.delete(f"/agents/{agent_id}")
    assert response.status_code == 202
    get_response = client.get(f"/agents/{agent_id}")
    assert get_response.status_code == 404

def test_delete_agent_not_found(authenticated_user):
    response = client.delete("/agents/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Agent not found"

def switch_user(user):
    app.dependency_overrides[get_current_user] = lambda: user
    
def test_agent_ownership(test_user, second_user):
    switch_user(test_user)    
    response = client.post("/agents" , json = {"hostname" : "server-A" , "status" : "online"})
    assert response.status_code == 201
    agent_id = response.json()["id"]

    switch_user(second_user)
    response = client.get(f"/agents/{agent_id}")
    assert response.status_code == 404
    app.dependency_overrides.pop(get_current_user, None)
