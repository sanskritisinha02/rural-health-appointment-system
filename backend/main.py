from fastapi import FastAPI
from backend.database import engine, Base
from backend.routes import patient

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Rural Health Appointment System")

app.include_router(patient.router)

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "Rural Health Appointment System is running"
    }

@app.get("/")
def root():
    return {"message": "Rural Health Appointment System API is running"}