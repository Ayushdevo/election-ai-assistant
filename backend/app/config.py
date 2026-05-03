import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str
    app_name: str = "Election AI Assistant"
    debug: bool = False
    rate_limit_requests: int = 10
    rate_limit_window: int = 60

    class Config:
        env_file = ".env"

settings = Settings()