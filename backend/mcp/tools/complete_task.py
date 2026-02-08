from sqlmodel import Session, select
from backend.db.engine import engine
from backend.db.models.task import Task
import uuid

async def complete_task_tool(task_id: str) -> bool:
    """Marks a task as completed"""
    with Session(engine) as session:
        task = session.get(Task, uuid.UUID(task_id))
        if not task:
            return False
        task.status = "completed"
        session.add(task)
        session.commit()
        session.refresh(task)
        return True
