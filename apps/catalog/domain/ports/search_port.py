from abc import ABC, abstractmethod


class SearchPort(ABC):

    @abstractmethod
    def search(self, query: str, limit: int = 5):
        pass
