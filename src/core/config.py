from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    ENVIRONMENT: str = "local"
    DATABASE_URL: str
    FIREBASE_CREDENTIALS_PATH: str = "./firebase-credentials.json"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
