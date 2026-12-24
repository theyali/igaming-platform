from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(hide_input_in_errors=True)

    postgres_user: str
    postgres_db: str
    postgres_host: str = "db"
    postgres_password: SecretStr
    postgres_port: int = 5432
    
    
settings = Settings()