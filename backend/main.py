
import logging
from datetime import UTC, datetime

from fastapi import FastAPI
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from prometheus_fastapi_instrumentator import Instrumentator

from telemetry import configure_tracing

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger("fs10")

app = FastAPI(
    title="FS10 CI/CD Application",
    description="FastAPI application for CI/CD, Docker and Observability",
    version="1.0.0",
)

# Configure OpenTelemetry tracing
configure_tracing()
FastAPIInstrumentor.instrument_app(app)

# Configure Prometheus metrics
Instrumentator().instrument(app).expose(app)


@app.get("/")
def home():
    logger.info("Home endpoint accessed")
    return {
        "message": "FS10 application is running",
        "status": "success",
    }


@app.get("/health")
def health_check():
    logger.info("Health check requested")
    return {
        "status": "healthy",
        "timestamp": datetime.now(UTC).isoformat(),
    }


@app.get("/api/status")
def api_status():
    logger.info("API status endpoint accessed")
    return {
        "application": "FS10",
        "message": "Backend API is working",
    }
