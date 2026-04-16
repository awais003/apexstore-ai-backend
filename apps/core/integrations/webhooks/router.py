from django.utils.module_loading import import_string
from apps.catalog.application.events.tagging_completed_handler import (
    TaggingCompletedHandler,
)
from apps.catalog.application.events.indexing_completed_handler import (
    IndexingCompletedHandler,
)
from apps.catalog.application.events.indexing_failed_handler import (
    IndexingFailedHandler,
)
from apps.catalog.application.events.tagging_failed_handler import TaggingFailedHandler
from apps.catalog.infrastracture.adapters.product_adapter import (
    ProductAdapter,
)
from apps.core.infrastracture.adapters.activity_log_adapter import (
    ActivityLogAdapter,
)


EVENT_HANDLERS = {
    # catalog
    "product.tagging.completed": lambda: TaggingCompletedHandler(
        product_port=ProductAdapter(),
        activity_log_port=ActivityLogAdapter(),
    ),
    "product.tagging.failed": lambda: TaggingFailedHandler(
        activity_log_port=ActivityLogAdapter()
    ),
    "product.indexing.completed": lambda: IndexingCompletedHandler(
        product_port=ProductAdapter(),
        activity_log_port=ActivityLogAdapter(),
    ),
    "product.indexing.failed": lambda: IndexingFailedHandler(
        activity_log_port=ActivityLogAdapter(),
    ),
}


def dispatch(event: str, payload: dict):
    factory = EVENT_HANDLERS.get(event)
    if not factory:
        raise ValueError(f"Unhandled event: {event}")

    handler = factory()
    handler.handle(payload)
