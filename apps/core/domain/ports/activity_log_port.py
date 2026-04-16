from abc import ABC, abstractmethod
from apps.core.domain.entities.activity_log import ActivityLog


class ActivityLogPort(ABC):

    @abstractmethod
    def save(self, log: ActivityLog):
        pass
