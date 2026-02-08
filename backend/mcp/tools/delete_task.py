from sqlmodel import Session
from backend.db.engine import engine
from backend.db.models.task import Task
import uuid

async def delete_task_tool(task_id: str) -> bool:
    """Deletes a task"""
    with Session(engine) as session:
        task = session.get(Task, uuid.UUID(task_id))
        if not task:
            return False
        session.delete(task)
        session.commit()
        return True
