from typing import Any, Dict, List, Optional, Union
from pydantic import AnyHttpUrl, EmailStr, validator
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str
    API_V1_STR: str = "/api/v1"
    
    # DATABASE
    DATABASE_URL: str
    
    # SECURITY
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # SUPERADMIN SEED
    SUPERADMIN_PHONE: str
    SUPERADMIN_PASSWORD: str
    
    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()
