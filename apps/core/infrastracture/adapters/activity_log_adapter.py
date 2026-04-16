from apps.core.domain.ports.activity_log_port import ActivityLogPort
from apps.core.models import ActivityLog as ActivityLogModel
from apps.core.domain.entities.activity_log import ActivityLog


class ActivityLogAdapter(ActivityLogPort):

    def save(self, log):
        ActivityLogModel.objects.create(
            user_id=log.user_id,
            action=log.action,
            model_name=log.model_name,
            object_id=log.object_id,
            changes=log.changes,
            status=log.status,
            created_at=log.created_at,
        )
