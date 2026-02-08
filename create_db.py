from dotenv import load_dotenv
load_dotenv()

from sqlmodel import SQLModel
from backend.db.engine import engine
from backend.db.models.task import Task
from backend.db.models.conversation import Conversation
from pydantic.v1 import registry

def create_db_and_tables():
    registry.register(Task)
    registry.register(Conversation)
    SQLModel.metadata.create_all(engine)
    print("Database and tables created!")

if __name__ == "__main__":
    create_db_and_tables()
