from pydantic import Field
from pydantic_settings import BaseSettings
from typing import List, Optional
import os

class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    APP_NAME: str = "DevRel Agent"
    DEBUG: bool = Field(default=False, env="DEBUG")
    ENVIRONMENT: str = Field(default="development", env="ENVIRONMENT")
    
    # Server
    HOST: str = Field(default="0.0.0.0", env="HOST")
    PORT: int = Field(default=8000, env="PORT")
    ALLOWED_ORIGINS: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:8000"],
        env="ALLOWED_ORIGINS"
    )
    
    # Database
    DATABASE_URL: str = Field(
        default="postgresql://user:password@localhost/devrel_agent",
        env="DATABASE_URL"
    )
    
    # Vector Database (Pinecone)
    PINECONE_API_KEY: str = Field(env="PINECONE_API_KEY")
    PINECONE_ENVIRONMENT: str = Field(env="PINECONE_ENVIRONMENT")
    PINECONE_INDEX_NAME: str = Field(default="devrel-knowledge", env="PINECONE_INDEX_NAME")
    
    # OpenAI
    OPENAI_API_KEY: str = Field(env="OPENAI_API_KEY")
    OPENAI_MODEL: str = Field(default="gpt-4", env="OPENAI_MODEL")
    
    # Social Media APIs
    TWITTER_API_KEY: Optional[str] = Field(default=None, env="TWITTER_API_KEY")
    TWITTER_API_SECRET: Optional[str] = Field(default=None, env="TWITTER_API_SECRET")
    TWITTER_ACCESS_TOKEN: Optional[str] = Field(default=None, env="TWITTER_ACCESS_TOKEN")
    TWITTER_ACCESS_SECRET: Optional[str] = Field(default=None, env="TWITTER_ACCESS_SECRET")
    
    REDDIT_CLIENT_ID: Optional[str] = Field(default=None, env="REDDIT_CLIENT_ID")
    REDDIT_CLIENT_SECRET: Optional[str] = Field(default=None, env="REDDIT_CLIENT_SECRET")
    REDDIT_USER_AGENT: str = Field(default="DevRelAgent/1.0", env="REDDIT_USER_AGENT")
    
    DISCORD_BOT_TOKEN: Optional[str] = Field(default=None, env="DISCORD_BOT_TOKEN")
    
    # GitHub
    GITHUB_ACCESS_TOKEN: Optional[str] = Field(default=None, env="GITHUB_ACCESS_TOKEN")
    GITHUB_WEBHOOK_SECRET: Optional[str] = Field(default=None, env="GITHUB_WEBHOOK_SECRET")
    
    # Redis (for Celery)
    REDIS_URL: str = Field(default="redis://localhost:6379", env="REDIS_URL")
    
    # Security
    SECRET_KEY: str = Field(env="SECRET_KEY")
    
    # Monitoring
    SENTRY_DSN: Optional[str] = Field(default=None, env="SENTRY_DSN")
    
    # Agent Settings
    MAX_RESPONSE_LENGTH: int = Field(default=500, env="MAX_RESPONSE_LENGTH")
    RESPONSE_DELAY_MIN: int = Field(default=30, env="RESPONSE_DELAY_MIN")  # seconds
    RESPONSE_DELAY_MAX: int = Field(default=300, env="RESPONSE_DELAY_MAX")  # seconds
    
    # Knowledge Base
    KNOWLEDGE_BASE_CHUNK_SIZE: int = Field(default=1000, env="KNOWLEDGE_BASE_CHUNK_SIZE")
    KNOWLEDGE_BASE_OVERLAP: int = Field(default=200, env="KNOWLEDGE_BASE_OVERLAP")
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# Global settings instance
settings = Settings() 