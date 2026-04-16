from celery import shared_task
from .router import dispatch


@shared_task(name="dispatch_webhook_task")
def dispatch_webhook_task(event, payload):
    dispatch(event, payload)
