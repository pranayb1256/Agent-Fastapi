from pydantic import BaseModel,Field
from typing import Optional,Dict,Any

class AgentBase(BaseModel):
    name:str=Field(...,description="The name of the agent")
    system_prompt:str=Field(...,description="The system prompt for the agent")

class AgentCreate(AgentBase):
    temperature: float = Field(default=0.7, ge=0.0, le=1.0)
    
class AgentResponse(AgentBase):
    id: str = Field(..., description="Database UUID string")
    is_active: bool
    
    # This instructs Pydantic to play nicely with ORM models later
    model_config = {"from_attributes": True}