"""
Configuration settings for AI Healthcare Analytics Platform
"""

import os
from typing import List, Dict
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Application settings"""
    
    # API Configuration
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "AI Healthcare Analytics Platform"
    VERSION: str = "2.0.0"
    
    # Server Configuration
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # CORS Configuration
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001"
    ]
    
    # Model Configuration
    MODEL_DIR: str = "models"
    MODEL_FILES: Dict[str, str] = {
        "diabetes": "diabetes_model.pkl",
        "heart": "heart_model.pkl", 
        "kidney": "kidney_model.pkl"
    }
    
    # Risk Classification Thresholds
    RISK_THRESHOLDS: Dict[str, float] = {
        "low": 0.35,
        "medium": 0.65,
        "high": 1.0
    }
    
    # Risk Color Mapping
    RISK_COLORS: Dict[str, str] = {
        "Low": "green",
        "Medium": "yellow",
        "High": "red"
    }
    
    # Logging Configuration
    LOG_LEVEL: str = "INFO"
    
    # Performance Configuration
    MAX_WORKERS: int = 4
    REQUEST_TIMEOUT: int = 30
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# Global settings instance
settings = Settings()

def get_settings() -> Settings:
    """Get application settings"""
    return settings
