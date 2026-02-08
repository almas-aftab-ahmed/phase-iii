from sqlmodel import Session
from backend.db.engine import engine
from backend.db.models.task import Task
import uuid

async def add_task_tool(user_id: str, task_text: str) -> str:
    """Adds a new todo task for a user"""
    with Session(engine) as session:
        task = Task(user_id=user_id, task_text=task_text)
        session.add(task)
        session.commit()
        session.refresh(task)
        return str(task.task_id)
