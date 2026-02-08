from sqlmodel import Session, select
from backend.db.engine import engine
from backend.db.models.task import Task
from typing import List, Optional
import uuid

async def list_tasks_tool(user_id: str, status: Optional[str] = "all") -> List[dict]:
    """Lists tasks for a user"""
    with Session(engine) as session:
        query = select(Task).where(Task.user_id == user_id)
        if status != "all":
            query = query.where(Task.status == status)
        
        tasks = session.exec(query).all()
        return [
            {
                "task_id": str(task.task_id),
                "user_id": task.user_id,
                "task_text": task.task_text,
                "status": task.status,
                "created_at": task.created_at.isoformat(),
                "updated_at": task.updated_at.isoformat(),
            }
            for task in tasks
        ]
