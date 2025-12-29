from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "Pay Later Service"
    environment: str = "development"
    database_url: str = "sqlite:///./paylater.db"
    jwt_secret_key: str = "CHANGE_ME"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 120


settings = Settings()
