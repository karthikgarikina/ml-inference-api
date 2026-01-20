import os
from celery import Celery

celery_app = Celery(
    "ml_worker",
    broker=os.getenv("RABBITMQ_URL"),
    backend=f"redis://{os.getenv('REDIS_HOST')}:{os.getenv('REDIS_PORT')}/0",
    include=["app.tasks"]
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
)
