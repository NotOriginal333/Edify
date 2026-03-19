from fastapi import FastAPI
from src.core.config import settings

app = FastAPI(title="Edify API", version="0.1.0")


@app.get("/health")
async def health_check():
    return {
        "status": "ok",
        "environment": settings.APP_ENV,
        "message": "Edify is running perfectly!"
    }
