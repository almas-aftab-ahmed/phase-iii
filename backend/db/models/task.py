from sqlmodel import Field, SQLModel
from typing import Annotated
from datetime import datetime
import uuid

class Task(SQLModel, table=True):
    task_id: Annotated[uuid.UUID, Field(default_factory=uuid.uuid4, primary_key=True)]
    user_id: str
    task_text: str
    status: Annotated[str, Field(default="pending")]
    created_at: Annotated[datetime, Field(default_factory=datetime.utcnow)]
    updated_at: Annotated[datetime, Field(default_factory=datetime.utcnow)]
