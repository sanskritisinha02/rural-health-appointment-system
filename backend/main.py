from fastapi import FastAPI
from sqlalchemy.orm import Session
from fastapi import Depends
from backend.database import engine, SessionLocal
from backend.models.patient import Patient
from backend.database import Base
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Rural Health Appointment System")

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "Rural Health Appointment System is running"
    }
@app.get("/")
def root():
    return {"message": "Rural Health Appointment System API is running"}

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

from backend.schemas.patient import PatientCreate, PatientResponse

@app.post("/patients", response_model=PatientResponse)
def create_patient(patient: PatientCreate, db: Session = Depends(get_db)):
    db_patient = Patient(
        name=patient.name,
        phone_number=patient.phone_number,
        age=patient.age,
        village=patient.village
    )
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient
