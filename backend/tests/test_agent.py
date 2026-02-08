import pytest
from sqlmodel import Session, SQLModel
from backend.db.engine import engine
from backend.db.models.conversation import Conversation
from backend.db.models.message import Message
from backend.db.models.task import Task
from backend.agents.todo_agent import TodoAgent
from backend.agents.memory import ConversationMemory
import uuid

@pytest.fixture(name="session_agent")
def session_agent_fixture():
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    SQLModel.metadata.drop_all(engine)

@pytest.fixture
def test_agent():
    return TodoAgent()

@pytest.mark.asyncio
async def test_agent_handle_add_task(session_agent: Session, test_agent: TodoAgent):
    user_id = "test_user_agent_1"
    response = await test_agent.handle("add buy milk", user_id)
    assert "Task added" in response
    assert "buy milk" in response

    tasks = session_agent.exec(select(Task).where(Task.user_id == user_id)).all()
    assert len(tasks) == 1
    assert tasks[0].task_text == "buy milk"

    # Verify conversation memory
    conversation_id = await test_agent.memory.get_latest_conversation(user_id)
    assert conversation_id is not None
    history = await test_agent.memory.get_conversation_history(conversation_id)
    assert len(history) == 1
    assert history[0]["text"] == "add buy milk"

@pytest.mark.asyncio
async def test_agent_handle_list_tasks(session_agent: Session, test_agent: TodoAgent):
    user_id = "test_user_agent_2"
    await test_agent.handle("add task one", user_id)
    await test_agent.handle("add task two", user_id)

    response = await test_agent.handle("list my tasks", user_id)
    assert "Your tasks:" in response
    assert "task one" in response
    assert "task two" in response

@pytest.mark.asyncio
async def test_agent_handle_complete_task(session_agent: Session, test_agent: TodoAgent):
    user_id = "test_user_agent_3"
    add_response = await test_agent.handle("add complete me", user_id)
    task_id = add_response.split("ID: ")[1].split("'")[0] # Extract task ID

    complete_response = await test_agent.handle(f"complete task {task_id}", user_id)
    assert "Task completed" in complete_response

    task = session_agent.get(Task, uuid.UUID(task_id))
    assert task.status == "completed"

@pytest.mark.asyncio
async def test_agent_handle_delete_task(session_agent: Session, test_agent: TodoAgent):
    user_id = "test_user_agent_4"
    add_response = await test_agent.handle("add delete me", user_id)
    task_id = add_response.split("ID: ")[1].split("'")[0] # Extract task ID

    delete_response = await test_agent.handle(f"delete task {task_id}", user_id)
    assert "Task deleted" in delete_response

    task = session_agent.get(Task, uuid.UUID(task_id))
    assert task is None

@pytest.mark.asyncio
async def test_agent_handle_update_task(session_agent: Session, test_agent: TodoAgent):
    user_id = "test_user_agent_5"
    add_response = await test_agent.handle("add old text", user_id)
    task_id = add_response.split("ID: ")[1].split("'")[0] # Extract task ID

    update_response = await test_agent.handle(f"update task {task_id} to new text", user_id)
    assert "Task updated" in update_response
    assert "new text" in update_response

    task = session_agent.get(Task, uuid.UUID(task_id))
    assert task.task_text == "new text"
