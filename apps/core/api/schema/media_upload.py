from ninja import Schema
from pydantic import field_validator

from django.conf import settings


class MediaUploadResponseSchema(Schema):
    path: str
    url: str
    type: str

    @field_validator("url", mode="before")
    @classmethod
    def assemble_full_url(cls, v):
        if not v:
            return None

        # 1. Handle external URLs (like Unsplash)
        path_str = v.name if hasattr(v, "name") else str(v)
        if path_str.startswith(("http://", "https://")):
            return path_str

        # 2. Extract the relative path correctly
        # Use .url if it's a FieldFile; it already includes /media/
        if hasattr(v, "url"):
            relative_path = v.url
        else:
            # If it's just a string, we ensure it has /media/ only once
            media_prefix = settings.MEDIA_URL  # e.g., "/media/"
            clean_path = path_str.lstrip("/")

            # If the path already starts with 'media/', don't add it again
            if clean_path.startswith("media/"):
                relative_path = f"/{clean_path}"
            else:
                relative_path = f"{media_prefix}{clean_path}"

        # 3. Combine with BASE_URL
        base_url = getattr(settings, "BASE_URL", "http://localhost:8000").rstrip("/")

        # Ensure relative_path starts with a slash for a clean join
        if not relative_path.startswith("/"):
            relative_path = f"/{relative_path}"

        return f"{base_url}{relative_path}"
