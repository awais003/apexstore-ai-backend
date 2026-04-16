from apps.catalog.domain.ports.product_port import ProductPort
from apps.core.domain.ports.activity_log_port import ActivityLogPort
from apps.core.domain.entities.activity_log import ActivityLog
from django.utils import timezone
import logging

logger = logging.getLogger(__name__)


class IndexingCompletedHandler:

    def __init__(
        self,
        product_port: ProductPort,
        activity_log_port: ActivityLogPort,
    ):
        self.product_port = product_port
        self.activity_log_port = activity_log_port

    def handle(self, payload):
        logger.info("start...handle indexing complete")

        # 1. get data
        data = payload.get("data", {})
        if not data:
            logger.error("Invalid data")
            return

        # 2. update indexing status
        product_ids = data["product_ids"]
        updated_count = self.product_port.bulk_mark_indexed(product_ids)

        # 3. save activity logs
        log = ActivityLog(
            action="UPDATE",
            model_name="Product",
            object_id="batch",
            status="completed",
            created_at=timezone.now(),
            changes={
                "batch_size": updated_count,
                "updated_fields": "is_indexed",
                "timestamp": str(timezone.now()),
            },
        )
        self.activity_log_port.save(log)

        logger.info(
            f"End...Indexing complete handler, {updated_count} product's indexed updated"
        )
