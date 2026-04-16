from datetime import datetime
from typing import Optional

from django.conf import settings
from ninja import Schema
from pydantic import computed_field, field_validator


class CategoryImage(Schema):
    path: str

    @field_validator("path", mode="before")
    @classmethod
    def clean_path_prefix(cls, value):
        """
        Logic: If Django or the DB provides a path with /media/,
        strip it out so the 'path' field remains pure 'products/img.jpg'.
        """
        if not value:
            return value

        # Convert Django FileField object to string if necessary
        path_str = str(value)

        # Get the prefix from settings (e.g., "media")
        media_prefix = settings.MEDIA_URL.strip("/")

        # 1. Remove leading slash
        path_str = path_str.lstrip("/")

        # 2. If it starts with 'media/', strip it
        if path_str.startswith(f"{media_prefix}/"):
            # This turns "media/products/img.jpg" -> "products/img.jpg"
            return path_str[len(media_prefix) :].lstrip("/")

        return path_str

    @computed_field
    @property
    def url(self) -> str | None:
        if not self.path:
            return None

        # 1. If it's already a full external URL, return as is
        if self.path.startswith(("http://", "https://")):
            return self.path

        # 2. Clean segments to avoid triple slashes or missing slashes
        base = settings.BASE_URL.rstrip("/")  # "http://localhost:8000"
        media = settings.MEDIA_URL.strip("/")  # "media"
        clean_path = self.path.lstrip("/")  # "media/product/image.jpg"

        # 3. THE FIX: Check if "media/" is already the start of the path
        # We check for "media/" specifically so we don't accidentally match
        # a folder named "mediaroom" or similar.
        if clean_path.startswith(f"{media}/"):
            return f"{base}/{clean_path}"

        # 4. If "media" is missing from the path, add it
        return f"{base}/{media}/{clean_path}"


class Category(Schema):
    id: int
    name: str
    slug: str
    description: Optional[str] = None
    image: Optional[CategoryImage] = None
    product_count: Optional[int] = None


class GetAllCategoriesResponseSchema(Schema):
    categories: list[Category]


class CategoryImageRequestSchema(Schema):
    path: str


class CreateCategoryRequestSchema(Schema):
    name: str
    slug: str
    image: CategoryImageRequestSchema
    description: Optional[str] = None


class UpdateCategoryRequestSchema(Schema):
    name: str
    image: CategoryImageRequestSchema
    description: Optional[str] = None
