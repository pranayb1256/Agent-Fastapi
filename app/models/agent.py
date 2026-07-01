from sqlalchemy import Column,Boolean,ForeignKey,Text,DateTime,String,Float
from sqlalchemy.orm import declarative_base,relationship
from sqlalchemy.sql import func
import uuid

Base = declarative_base()

class AgentRecord(Base):
    __tablename__="Agents"
    
    id=Column(String,primary_key=True,default=lambda:str(uuid.uuid4))
    name=Column(String,unique=True,index=True,nullable=False)
    system_instruction = Column(Text,nullable=False)
    temperature = Column(Float,default=0.7)
    is_active=Column(Boolean,default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    sessions = relationship("AgentSession",back_populates="agent")

class AgentSession(Base):
    __tablename__="agent_sessions"
    
    id=Column(String,primary_key=True,default=lambda:str(uuid.uuid4()))
    agent_id=Column(String,ForeignKey("agents.id"),nullable=False)
    user_id = Column(String,index=True,nullable=False)
    created_at = Column(DateTime(timezone=True),server_default=func.now())
    agent = relationship("AgentRecord", back_populates="sessions")