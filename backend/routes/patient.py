from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database import SessionLocal
from backend.models.patient import Patient
from backend.schemas.patient import PatientCreate, PatientResponse
from backend.database import get_db

router = APIRouter(
    prefix="/patients",
    tags=["Patient"]
)

#Create Patient
@router.post("/", response_model=PatientResponse)
def create_patient(patient: PatientCreate, db: Session = Depends(get_db)):

    existing_patient = db.query(Patient).filter(
        Patient.phone_number == patient.phone_number
    ).first()

    if existing_patient:
        raise HTTPException(
            status_code=400,
            detail="Patient with this phone number already exists"
        )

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


#Get all patient
@router.get("/", response_model=list[PatientResponse])
def get_patients(db: Session = Depends(get_db)):
    return db.query(Patient).all()

#Get patients by phone number
@router.get("/{phone_number}", response_model=PatientResponse)
def get_patient_by_phone(phone_number: str, db: Session = Depends(get_db)):

    patient = db.query(Patient).filter(
        Patient.phone_number == phone_number
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return patient