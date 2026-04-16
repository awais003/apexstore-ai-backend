from abc import ABC, abstractmethod
from typing import Dict, Any


class UserPort(ABC):

    @abstractmethod
    def create_user(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        pass

    @abstractmethod
    def exists_by_email(self, email: str) -> bool:
        pass

    @abstractmethod
    def get_user_by_email(self, email: str) -> Dict:
        pass

    @abstractmethod
    def update_password(self, id: int, password: str):
        pass

    @abstractmethod
    def get_user_by_uid(self, uid: str) -> Dict:
        pass
