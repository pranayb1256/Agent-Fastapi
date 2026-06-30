from pydantic_settings import BaseSettings,SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    PROJECT_NAME: str = "Agent Orchestrator"
    API_V1_STR: str = "/api/v1"
    
   # Database configurations (Defaults to a local Postgres string)
    DATABASE_URL: str = Field(
        default="postgresql+asyncpg://postgres:postgres@localhost:5432/agent_db"
    )
    
    # External API Keys (Required for agents later, but validated on boot)
    OPENAI_API_KEY: str = Field(default="mocked-key-for-now")

    # Instructs Pydantic to read from a .env file if it exists
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)

# Instantiate a single global settings object
settings = Settings()