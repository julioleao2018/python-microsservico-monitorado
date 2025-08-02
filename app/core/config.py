import os

class Settings:
    PROJECT_NAME: str = "Microserviço Monitorado"
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")

settings = Settings()