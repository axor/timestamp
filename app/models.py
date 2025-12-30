from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, String
from .database import Base

class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    source = Column(String(50), nullable=True)       # ej: "termux", "sensor", "manual"
    description = Column(String(255), nullable=True) # comentario opcional
