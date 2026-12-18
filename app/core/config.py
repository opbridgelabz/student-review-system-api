from pydantic_settings import BaseSettings, SettingsConfigDict

# contains common application configuration and reusable infrastructure

class Settings(BaseSettings):

    APP_NAME: str = "Student Review System"

    DB_HOST: str
    DB_PORT: int = 3306
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )


settings = Settings()