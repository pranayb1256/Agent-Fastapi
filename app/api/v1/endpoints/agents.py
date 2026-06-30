from fastapi import APIRouter, HTTPException, Depends,status
from app.schemas.agent import AgentCreate,AgentResponse
import uuid

router = APIRouter()

MOCK_DB = {}

@router.post("/",response_model=AgentResponse,status_code=status.HTTP_201_CREATED)
async def create_agent(payload: AgentCreate):
   """
    Core Backend Pattern: Create a Resource.
    Validates input data, generates operational metadata, and updates state.
    """
   if payload.name.lower() == "admin":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Agent name 'admin' is reserved and cannot be used."
        )
   generated_id = str(uuid.uuid4())
   
   new_agent_record = {
       **payload.model_dump(),
         "id": generated_id,
         "is_active": True
   }
   MOCK_DB[generated_id] = new_agent_record
   return new_agent_record