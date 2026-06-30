from fastapi import FastAPI
from app.core.config import settings
from app.api.v1.router import api_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    description="Production-grade core backend for AI Agent orchestration."
)

# Connect all application routes under the configured prefix (/api/v1)
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/healthz", tags=["System"])
async def health_check():
    """Liveness probe used by container orchestrators (like Kubernetes)"""
    return {"status": "healthy"}