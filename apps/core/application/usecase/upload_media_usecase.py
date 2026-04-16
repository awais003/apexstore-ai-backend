from apps.core.infrastracture.adapters.media_storage_adapter import MediaStorageAdapter


class UploadMediaUsecase:

    def __init__(self, media_storage: MediaStorageAdapter) -> None:
        self.media_storage = media_storage

    def execute(self, content: bytes, filename: str, type: str) -> dict:
        path = self.media_storage.save(content=content, filename=filename, folder=type)

        return {"path": path, "url": self.media_storage.get_url(path), "type": type}
