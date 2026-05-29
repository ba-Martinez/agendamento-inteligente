from celery import Celery
from app.config import settings

# Forçamos o prefixo correto que o Kombu/Celery esperam para o SQLAlchemy
broker_url = f"sqla+{settings.REDIS_URL}"
result_backend = f"db+{settings.REDIS_URL}"

celery_instance = Celery(
    "agendamento_worker",
    broker=broker_url,
    backend=result_backend
)

celery_instance.conf.update(
    task_track_started=True,
    timezone="America/Sao_Paulo",
    enable_utc=True,
    imports=["app.workers.tasks"]
)