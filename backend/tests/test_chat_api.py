import pytest
from httpx import AsyncClient
from backend.api.main import app
from backend.db.engine import engine
from backend.db.models.task import Task
from sqlmodel import Session, SQLModel
import uuid

@pytest.fixture(name="session_api")
def session_api_fixture():
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    SQLModel.metadata.drop_all(engine)

@pytest.mark.asyncio
async def test_root_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Todo AI Chatbot API"}

@pytest.mark.asyncio
async def test_chat_endpoint_unauthenticated():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post("/api/chat", json={"user_id": "test_user", "message": "add new task"})
    # Expect 401 due to authentication middleware
    assert response.status_code == 401
    assert response.json() == {"detail": "Not authenticated"}

@pytest.mark.asyncio
async def test_chat_endpoint_authenticated_add_task(session_api: Session):
    async with AsyncClient(app=app, base_url="http://test") as client:
        user_id = "test_user_chat_1"
        message = "add buy bread"
        headers = {"Authorization": "Bearer test_token"} # Use a dummy token for now
        response = await client.post("/api/chat", json={"user_id": user_id, "message": message}, headers=headers)
    
    assert response.status_code == 200
    assert "Task added" in response.json()["response"]
    assert "buy bread" in response.json()["response"]

    tasks = session_api.exec(select(Task).where(Task.user_id == user_id)).all()
    assert len(tasks) == 1
    assert tasks[0].task_text == "buy bread"

@pytest.mark.asyncio
async def test_chat_endpoint_authenticated_list_tasks(session_api: Session):
    async with AsyncClient(app=app, base_url="http://test") as client:
        user_id = "test_user_chat_2"
        headers = {"Authorization": "Bearer test_token"}

        # Add tasks first
        await client.post("/api/chat", json={"user_id": user_id, "message": "add task one"}, headers=headers)
        await client.post("/api/chat", json={"user_id": user_id, "message": "add task two"}, headers=headers)

        response = await client.post("/api/chat", json={"user_id": user_id, "message": "list my tasks"}, headers=headers)
    
    assert response.status_code == 200
    assert "Your tasks:" in response.json()["response"]
    assert "task one" in response.json()["response"]
    assert "task two" in response.json()["response"]

@pytest.mark.asyncio
async def test_chat_endpoint_authenticated_complete_task(session_api: Session):
    async with AsyncClient(app=app, base_url="http://test") as client:
        user_id = "test_user_chat_3"
        headers = {"Authorization": "Bearer test_token"}

        # Add task
        add_response = await client.post("/api/chat", json={"user_id": user_id, "message": "add complete this"}, headers=headers)
        task_id = add_response.json()["response"].split("ID: ")[1].split("'")[0]

        # Complete task
        complete_response = await client.post("/api/chat", json={"user_id": user_id, "message": f"complete task {task_id}"}, headers=headers)
        assert complete_response.status_code == 200
        assert "Task completed" in complete_response.json()["response"]

        task = session_api.get(Task, uuid.UUID(task_id))
        assert task.status == "completed"

