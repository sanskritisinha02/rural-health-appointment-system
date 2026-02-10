from pydantic import BaseModel
from datetime import datetime

class PatientCreate(BaseModel):
    name: str
    phone_number: str
    age: int
    village: str

class PatientResponse(PatientCreate):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True