from fastapi import FastAPI

from app.core.config import settings
from app.api.v1.router import api_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

@app.get("/")
def root():
    return {
        "message": "Smart Door Lock API",
        "version": settings.APP_VERSION
    }

app.include_router(api_router)