from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .tasks import dispatch_webhook_task
import logging

logger = logging.getLogger(__name__)


@api_view(["POST"])
def ai_webhook(request):
    logger.info(f"webook event received: {request.data}")
    payload = request.data
    event = payload["event"]
    task_id = payload.get("meta", {}).get("task_id")

    if not event or not task_id:
        return Response("Invalid data", status=status.HTTP_400_BAD_REQUEST)

    logger.info(f"Event dispatched")
    dispatch_webhook_task.delay(event, payload)  # type: ignore

    logger.info(f"Event {event} queued for Celery.")
    return Response(status=status.HTTP_200_OK)
