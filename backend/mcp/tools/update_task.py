from sqlmodel import Session
from backend.db.engine import engine
from backend.db.models.task import Task
import uuid

async def update_task_tool(task_id: str, new_text: str) -> bool:
    """Updates a task's text"""
    with Session(engine) as session:
        task = session.get(Task, uuid.UUID(task_id))
        if not task:
            return False
        task.task_text = new_text
        session.add(task)
        session.commit()
        session.refresh(task)
        return True
