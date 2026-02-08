from sqlmodel import Field, SQLModel, Relationship
from typing import Optional
from datetime import datetime
import uuid
from .conversation import Conversation

class Message(SQLModel, table=True):
    message_id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    conversation_id: uuid.UUID = Field(foreign_key="conversation.conversation_id")
    user_id: str
    text: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    conversation: Optional["Conversation"] = Relationship(back_populates="messages")
