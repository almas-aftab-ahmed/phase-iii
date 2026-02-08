from sqlmodel import Field, SQLModel, Relationship
from typing import List, Optional
from datetime import datetime
import uuid
from .message import Message

class Conversation(SQLModel, table=True):
    conversation_id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    messages: List["Message"] = Relationship(back_populates="conversation")
