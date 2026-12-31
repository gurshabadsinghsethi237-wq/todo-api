from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.main import app
from app.database import get_session

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
SQLModel.metadata.create_all(engine)

def override_get_session():
    with Session(engine) as session:
        yield session

app.dependency_overrides[get_session] = override_get_session
client = TestClient(app)

def test_auth_and_todo_flow():
    res = client.post("/auth/register", json={"username": "testuser", "password": "secret"})
    assert res.status_code == 201

    res = client.post("/auth/login", data={"username": "testuser", "password": "secret"})
    assert res.status_code == 200
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    res = client.post("/tasks/", json={"title": "Ship portfolio project"}, headers=headers)
    assert res.status_code == 201
    res = client.get("/tasks/", headers=headers)
    assert len(res.json()) == 1
