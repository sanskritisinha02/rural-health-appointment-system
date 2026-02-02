from fastapi import FastAPI

app = FastAPI(title="Rural Health Appointment System")

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "Rural Health Appointment System is running"
    }
