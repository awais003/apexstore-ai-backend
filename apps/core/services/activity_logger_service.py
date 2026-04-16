

from apps.core.models import ActivityLog
from django.utils import timezone


class ActivityLoggerService:

    @staticmethod
    def log_activity(action, model_name, object_id, changes: dict, user_id):
        return ActivityLog.objects.create( # type: ignore
            action=action,
            model_name=model_name,
            object_id=object_id,
            changes=changes,
            user_id=user_id,
            created_at=timezone.now(),
        )
