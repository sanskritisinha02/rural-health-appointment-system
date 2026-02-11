from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class PatientBase(BaseModel):
    name: str
    phone_number: str
    age: Optional[int] = None
    village: Optional[str] = None

class PatientCreate(PatientBase):
    pass

class PatientResponse(PatientBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)