from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Task:
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    description = Column(String)
    is_active = Column(Boolean, default=True)

    user_id = Column(String, ForeignKey("users.id"))
    owner = relationship("User", back_populates="tasks")
