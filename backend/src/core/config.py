from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):

    APP_NAME: str
    APP_VERSION: str
    DEBUG: bool = False

    DATABASE_URL: str

    CHROMA_HOST: str
    CHROMA_PORT: int

    REDIS_URL: str

    EMBEDDING_MODEL: str
    EMBEDDING_DIMENSION: int

    CHUNK_SIZE: int
    CHUNK_OVERLAP: int
    TOP_K: int

    MAX_UPLOAD_SIZE_MB: int

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        extra="ignore"
    )


settings = Settings()