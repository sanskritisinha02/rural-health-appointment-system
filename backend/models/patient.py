from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from backend.database import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    phone_number = Column(String, nullable=False)
    age = Column(Integer)
    village = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
