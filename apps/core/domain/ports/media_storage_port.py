from abc import abstractmethod


class MediaStoragePort:

    @abstractmethod
    def save(self, content: bytes, filename: str, folder: str) -> str:
        pass

    @abstractmethod
    def get_url(self, path: str) -> str:
        pass
