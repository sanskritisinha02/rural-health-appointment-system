from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from backend.database import Base

class Patient(Base):
    __tablename__ = "patients"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    phone_number = Column(String, unique=True, index=True, nullable=False)
    age = Column(Integer, nullable=True)
    village = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)