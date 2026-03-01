import pytest
from app import create_app
from extensions import db


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"

    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client
        with app.app_context():
            db.drop_all()


def test_valid_transition(client):
    project = client.post("/projects", json={"name": "Test Project"})
    project_id = project.get_json()["id"]

    task = client.post("/tasks", json={
        "title": "Test Task",
        "description": "Test Desc",
        "project_id": project_id
    })
    task_id = task.get_json()["id"]

    response = client.put(f"/tasks/{task_id}/state", json={"state": "IN_PROGRESS"})
    assert response.status_code == 200


def test_invalid_transition(client):
    project = client.post("/projects", json={"name": "Test Project"})
    project_id = project.get_json()["id"]

    task = client.post("/tasks", json={
        "title": "Test Task",
        "description": "Test Desc",
        "project_id": project_id
    })
    task_id = task.get_json()["id"]

    response = client.put(f"/tasks/{task_id}/state", json={"state": "COMPLETED"})
    assert response.status_code == 400