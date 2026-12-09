
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    GEMINI_API_KEY: str

    GEMINI_MODEL: str = "gemini-3.5-flash-lite"

    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"

    DATABASE_URL: str

    REDIS_URL: str

    QDRANT_URL: str = "http://localhost:6333"

    QDRANT_COLLECTION: str = "documents"

    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 150
    TOP_K: int = 5

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
