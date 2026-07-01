from fastapi import APIRouter, HTTPException, Depends,status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.schemas.agent import AgentCreate,AgentResponse
from app.core.database import get_db
from app.models.agent import AgentRecord
import uuid
router = APIRouter()

router = APIRouter()

@router.post("/",response_model=AgentResponse,status_code=status.HTTP_201_CREATED)
async def create_agent(
    payload:AgentCreate,
    db:AsyncSession=Depends(get_db)
):
    result=db.execute(select(AgentRecord).where(AgentRecord.name==payload.name))
    existing_agent = result.scalars().first()
    
    if existing_agent:
        raise HTTPException(status_code=400,detail="Agent name already")
    
    new_agent = AgentRecord(
        name=payload.name,
        system_instruction=payload.system_instruction,
        temperature=payload.temperature
    )
    
    db.add(new_agent)
    await db.commit()
    await db.refresh(new_agent) # Fetch the generated ID and timestamps
    
    # FastAPI automatically converts the SQLAlchemy model back to the Pydantic AgentResponse
    return new_agent
    
    
    
    