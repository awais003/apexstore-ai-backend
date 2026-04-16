import os
import uuid

from django.core.files.storage import default_storage

from apps.core.domain.ports.media_storage_port import MediaStoragePort
from django.core.files.base import ContentFile
from django.core.exceptions import PermissionDenied as DjangoPermissionDenied

from apps.core.exceptions import StorageAccessDenied, StorageSystemError


class MediaStorageAdapter(MediaStoragePort):

    def save(self, content: bytes, filename: str, folder: str = "uploads") -> str:
        ext = os.path.splitext(filename)[1]
        unique_name = f"{folder}/{uuid.uuid4()}{ext}"

        try:
            path = default_storage.save(unique_name, ContentFile(content))

            return path
        except DjangoPermissionDenied as e:
            raise StorageAccessDenied("storage access denied")
        except OSError as e:
            raise StorageSystemError(str(e)) from e

    def get_url(self, path: str) -> str:
        return default_storage.url(path)
