import os
from typing import List
from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Database connection
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/chatdb")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Chat model
class Chat(Base):
    __tablename__ = "chats"
    id = Column(Integer, primary_key=True, index=True)
    human_message = Column(Text, nullable=False)
    ai_assistant_message = Column(Text, nullable=False)

# Create tables
Base.metadata.create_all(bind=engine)

# CRUD operations
def create_chat(human_message: str, ai_assistant_message: str) -> Chat:
    session = SessionLocal()
    chat = Chat(human_message=human_message, ai_assistant_message=ai_assistant_message)
    session.add(chat)
    session.commit()
    session.refresh(chat)
    session.close()
    return chat

def get_chat(chat_id: int) -> Chat:
    session = SessionLocal()
    chat = session.query(Chat).filter(Chat.id == chat_id).first()
    session.close()
    return chat

def get_all_chats() -> List[Chat]:
    session = SessionLocal()
    chats = session.query(Chat).all()
    session.close()
    return chats

def update_chat(chat_id: int, human_message: str = None, ai_assistant_message: str = None) -> Chat:
    session = SessionLocal()
    chat = session.query(Chat).filter(Chat.id == chat_id).first()
    if chat:
        if human_message is not None:
            chat.human_message = human_message
        if ai_assistant_message is not None:
            chat.ai_assistant_message = ai_assistant_message
        session.commit()
        session.refresh(chat)
    session.close()
    return chat

def delete_chat(chat_id: int) -> bool:
    session = SessionLocal()
    chat = session.query(Chat).filter(Chat.id == chat_id).first()
    if chat:
        session.delete(chat)
        session.commit()
        session.close()
        return True
    session.close()
    return False