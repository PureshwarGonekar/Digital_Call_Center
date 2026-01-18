from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Digital Call Center"
    DATABASE_URL: str
    REDIS_URL: str
    CHROMA_HOST: str = "chromadb"
    CHROMA_PORT: int = 8000
    LOG_LEVEL: str = "INFO"
    SECRET_KEY: str = "changethis"
    HUGGINGFACE_API_KEY: str = "your_hf_token_here"
    
    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()
