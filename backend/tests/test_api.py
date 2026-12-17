import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db import Base, engine


@pytest.fixture()
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as test_client:
        yield test_client


def test_health_and_agent_catalog(client):
    assert client.get("/health").status_code == 200
    response = client.get("/api/agents")
    assert response.status_code == 200
    assert len(response.json()) == 13


def test_task_and_meeting_persistence(client):
    task = client.post("/api/tasks", json={"title": "Review landing page", "agent_id": "pixel"})
    assert task.status_code == 201
    assert task.json()["status"] == "Pending"
    meeting = client.post("/api/meetings", json={
        "title": "Creative review", "participant_ids": ["ollie", "lumi", "pixel"]
    })
    assert meeting.status_code == 201
    assert client.get("/api/tasks").json()[0]["title"] == "Review landing page"
    assert client.get("/api/meetings").json()[0]["title"] == "Creative review"


def test_approval_is_required_and_decision_is_one_time(client):
    request = client.post("/api/approvals", json={
        "action_type": "send_email", "description": "Send proposal to prospect",
        "requested_by": "mori"
    })
    assert request.status_code == 201
    approval_id = request.json()["id"]
    decision = client.post(f"/api/approvals/{approval_id}/decision",
                           json={"decision": "Approved", "note": "Reviewed"})
    assert decision.status_code == 200
    repeated = client.post(f"/api/approvals/{approval_id}/decision",
                           json={"decision": "Rejected"})
    assert repeated.status_code == 409
