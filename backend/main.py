
from datetime import UTC, datetime

from fastapi import FastAPI

app = FastAPI(
    title="FS10 CI/CD Application",
    description="FastAPI application for CI/CD, Docker and Observability",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "FS10 application is running",
        "status": "success"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now(UTC).isoformat()
    }

@app.get("/api/status")
def api_status():
    return {
        "application": "FS10",
        "message": "Backend API is working"
    }
