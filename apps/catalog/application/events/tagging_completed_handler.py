from apps.catalog.domain.ports.product_port import ProductPort
from apps.core.domain.ports.activity_log_port import ActivityLogPort
from apps.core.domain.entities.activity_log import ActivityLog
from django.utils import timezone
import logging

logger = logging.getLogger(__name__)


class TaggingCompletedHandler:

    def __init__(
        self,
        product_port: ProductPort,
        activity_log_port: ActivityLogPort,
    ):
        self.product_port = product_port
        self.activity_log_port = activity_log_port

    def handle(self, payload):
        logger.info("start.... Tagging complete handler")

        # 1. get data
        data = payload.get("data", {})
        if not data:
            logger.error("Invalid data")
            return

        # 2. update ai tags
        updated_count = self.product_port.bulk_update_tags(data)

        # 3. save activity logs
        log = ActivityLog(
            action="UPDATE",
            model_name="Product",
            object_id="batch",
            status="completed",
            created_at=timezone.now(),
            changes={
                "batch_size": updated_count,
                "updated_fields": "metadata.ai_tags",
                "timestamp": str(timezone.now()),
            },
        )
        self.activity_log_port.save(log)

        logger.info(
            f"End...Tagging complete handler, {updated_count} product's tags updated"
        )
