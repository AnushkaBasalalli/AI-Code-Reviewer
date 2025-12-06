"""Configuration settings for the application."""
import os
from typing import Optional

class Settings:
    """Application settings."""
    
    # API Keys
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    
    # API Configuration
    API_TITLE: str = "AI Code Reviewer API"
    API_VERSION: str = "1.0.0"
    
    # CORS
    CORS_ORIGINS: list = ["http://localhost:3000", "http://localhost:5173"]
    
    # LLM Configuration
    OPENAI_MODEL: str = "gpt-4"
    MAX_TOKENS: int = 2000
    TEMPERATURE: float = 0.3

settings = Settings()

