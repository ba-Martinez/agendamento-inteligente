import os

class Settings:
    PROJECT_NAME: str = "Sistema de Agendamento Inteligente"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./agendamentos.db")
    REDIS_URL: str = os.getenv("REDIS_URL", "sqlite:///./celery_broker.db")

settings = Settings()