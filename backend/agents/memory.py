from typing import List, Dict, Any
from sqlmodel import Session, select
from backend.db.engine import engine
from backend.db.models.conversation import Conversation
from backend.db.models.message import Message
import uuid
from datetime import datetime

class ConversationMemory:
    def __init__(self):
        pass

    async def create_conversation(self, user_id: str) -> uuid.UUID:
        """Creates a new conversation for a user."""
        with Session(engine) as session:
            conversation = Conversation(user_id=user_id)
            session.add(conversation)
            session.commit()
            session.refresh(conversation)
            return conversation.conversation_id

    async def add_message(self, conversation_id: uuid.UUID, user_id: str, text: str):
        """Adds a message to an existing conversation."""
        with Session(engine) as session:
            message = Message(conversation_id=conversation_id, user_id=user_id, text=text)
            session.add(message)
            session.commit()

    async def get_conversation_history(self, conversation_id: uuid.UUID) -> List[Dict[str, Any]]:
        """Retrieves the message history for a given conversation."""
        with Session(engine) as session:
            messages = session.exec(
                select(Message)
                .where(Message.conversation_id == conversation_id)
                .order_by(Message.timestamp)
            ).all()
            return [
                {"user_id": msg.user_id, "text": msg.text, "timestamp": msg.timestamp.isoformat()}
                for msg in messages
            ]

    async def get_latest_conversation(self, user_id: str) -> Optional[uuid.UUID]:
        """Retrieves the latest conversation ID for a user."""
        with Session(engine) as session:
            conversation = session.exec(
                select(Conversation)
                .where(Conversation.user_id == user_id)
                .order_by(Conversation.created_at.desc())
            ).first()
            return conversation.conversation_id if conversation else None
