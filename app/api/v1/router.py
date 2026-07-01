from fastapi import APIRouter
from app.api.v1.endpoints import agents

api_router = APIRouter()

# All endpoints in agents.py are prefixed with /agents and grouped together
api_router.include_router(agents.router, prefix="/agents", tags=["Agents"])