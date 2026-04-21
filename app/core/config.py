from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    APP_NAME: str = "MHTECHIN Business Hub"
    DEBUG: bool = False
    SECRET_KEY: str = "change-this-secret-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    REFRESH_TOKEN_EXPIRE_DAYS: int = 30
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@localhost:5432/mhtechin_db"
    CORS_ORIGINS: List[str] = ["http://localhost:5173","http://localhost:3000"]
    UPLOAD_DIR: str = "uploads"
    MAX_FILE_SIZE_MB: int = 10
    RAZORPAY_KEY_ID: str = ""
    RAZORPAY_KEY_SECRET: str = ""
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    EMAIL_FROM: str = "noreply@mhtechin.com"
    FAST2SMS_API_KEY: str = ""
    TWILIO_SID: str = ""
    TWILIO_AUTH_TOKEN: str = ""
    TWILIO_FROM: str = ""
    class Config:
        env_file = ".env"
settings = Settings()
