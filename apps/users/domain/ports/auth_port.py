from abc import ABC, abstractmethod
from typing import Optional, Dict


class AuthPort(ABC):

    @abstractmethod
    def authenticate(self, username: str, password: str) -> Dict:
        pass
