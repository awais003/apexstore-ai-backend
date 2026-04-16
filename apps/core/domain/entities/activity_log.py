from dataclasses import dataclass
from datetime import datetime
from typing import Optional, Dict, Any
from .entity import Entity


class ActivityLog(Entity):

    def __init__(
        self,
        action: str,
        model_name: str,
        object_id: str,
        status: str,
        created_at: datetime,
        id: int | None = None,
        user_id: int | None = None,
        changes: Dict | None = None,
    ) -> None:
        self.action = action
        self.model_name = model_name
        self.object_id = object_id
        self.status = status
        self.created_at = created_at
        self.id = id
        self.user_id = user_id
        self.changes = changes
