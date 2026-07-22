from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    anthropic_api_key: str

settings = Settings()
