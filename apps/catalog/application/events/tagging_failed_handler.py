from apps.core.domain.ports.activity_log_port import ActivityLogPort
from apps.core.domain.entities.activity_log import ActivityLog
from django.utils import timezone
import logging

logger = logging.getLogger(__name__)


class TaggingFailedHandler:

    def __init__(self, activity_log_port: ActivityLogPort):
        self.activity_log_port = activity_log_port

    def handle(self, payload):
        logger.info("start...tagging failed handler")

        # 1. get error data from payload
        data = payload.get("data", "")

        # 2. save log
        log = ActivityLog(
            action="UPDATE",
            model_name="Product",
            object_id="batch",
            status="failed",
            created_at=timezone.now(),
            changes={
                "batch_size": 0,
                "updated_fields": "metadata.ai_tags",
                "error": str(data),
                "timestamp": str(timezone.now()),
            },
        )
        self.activity_log_port.save(log=log)

        logger.info("end...tagging failed handler")
