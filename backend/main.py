"""
SprintPilot AI

Application entry point.
"""

from fastapi import FastAPI

from core.config import settings
from core.logging import logger


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)


@app.get("/")
def health():
    """
    Health check endpoint.
    """
    logger.info("Health endpoint called")

    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.APP_ENV,
        "status": "running",
    }


if __name__ == "__main__":
    import uvicorn

    logger.info("Starting SprintPilot AI")

    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True,
    )