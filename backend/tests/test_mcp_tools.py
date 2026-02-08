import pytest
from sqlmodel import Session
from backend.db.engine import engine
from backend.db.models.task import Task
from backend.mcp.tools.add_task import add_task_tool
from backend.mcp.tools.complete_task import complete_task_tool
from backend.mcp.tools.delete_task import delete_task_tool
from backend.mcp.tools.list_tasks import list_tasks_tool
from backend.mcp.tools.update_task import update_task_tool
import uuid

# Helper to create all tables for testing
@pytest.fixture(name="session")
def session_fixture():
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    SQLModel.metadata.drop_all(engine)

@pytest.mark.asyncio
async def test_add_task_tool(session: Session):
    user_id = "test_user_1"
    task_text = "Buy groceries"
    task_id = await add_task_tool(user_id, task_text)
    assert task_id is not None
    assert isinstance(uuid.UUID(task_id), uuid.UUID)

    task = session.get(Task, uuid.UUID(task_id))
    assert task is not None
    assert task.user_id == user_id
    assert task.task_text == task_text
    assert task.status == "pending"

@pytest.mark.asyncio
async def test_list_tasks_tool(session: Session):
    user_id = "test_user_2"
    await add_task_tool(user_id, "Task A")
    await add_task_tool(user_id, "Task B")
    tasks = await list_tasks_tool(user_id)
    assert len(tasks) == 2
    assert any(t["task_text"] == "Task A" for t in tasks)
    assert any(t["task_text"] == "Task B" for t in tasks)

    pending_tasks = await list_tasks_tool(user_id, status="pending")
    assert len(pending_tasks) == 2

    completed_tasks = await list_tasks_tool(user_id, status="completed")
    assert len(completed_tasks) == 0

@pytest.mark.asyncio
async def test_complete_task_tool(session: Session):
    user_id = "test_user_3"
    task_id = await add_task_tool(user_id, "Task to complete")
    success = await complete_task_tool(task_id)
    assert success is True
    task = session.get(Task, uuid.UUID(task_id))
    assert task.status == "completed"

    # Test completing a non-existent task
    success_fail = await complete_task_tool(str(uuid.uuid4()))
    assert success_fail is False

@pytest.mark.asyncio
async def test_update_task_tool(session: Session):
    user_id = "test_user_4"
    task_id = await add_task_tool(user_id, "Old task text")
    new_text = "New task text"
    success = await update_task_tool(task_id, new_text)
    assert success is True
    task = session.get(Task, uuid.UUID(task_id))
    assert task.task_text == new_text

    # Test updating a non-existent task
    success_fail = await update_task_tool(str(uuid.uuid4()), "Non existent")
    assert success_fail is False

@pytest.mark.asyncio
async def test_delete_task_tool(session: Session):
    user_id = "test_user_5"
    task_id = await add_task_tool(user_id, "Task to delete")
    success = await delete_task_tool(task_id)
    assert success is True
    task = session.get(Task, uuid.UUID(task_id))
    assert task is None

    # Test deleting a non-existent task
    success_fail = await delete_task_tool(str(uuid.uuid4()))
    assert success_fail is False
