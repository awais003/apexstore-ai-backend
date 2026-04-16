from ninja import Schema
from typing import List, Optional
from django.conf import settings
from pydantic import computed_field, field_validator
from apps.catalog.api.schema.category_schema import Category


class ProductImageSchema(Schema):
    id: int
    path: str
    is_feature: bool
    # url: Optional[str] = None
    alt_text: str | None = None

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


class ProductSchema(Schema):
    id: int
    name: str
    slug: str
    price: float
    sku: str
    stock_quantity: int
    is_active: bool
    is_indexed: bool
    is_tagged: bool
    low_stock_threshold: int
    images: List[ProductImageSchema]
    tags: List[str] = []
    category_id: int | None = None
    ai_score: float | None = None
    inventory_velocity: str | None = None
    description: str | None = None
    category: Category | None = None


class PaginatedProductSchema(Schema):
    items: List[ProductSchema]
    total_count: int

    class Config:
        from_attributes = True


class TaggingRequestSchema(Schema):
    product_ids: List[int]


class IndexingRequestSchema(Schema):
    product_ids: List[int]


class IndexingResponseSchema(Schema):
    task_id: str
    message: str


class TaggingResponseSchema(Schema):
    task_id: str
    message: str


class CreateProductImageSchema(Schema):
    path: str
    alt_text: str
    is_feature: bool = False


class UpdateProductImageSchema(Schema):
    path: str
    alt_text: str
    is_feature: bool = False
    id: int | None = None


class CreateProductSchema(Schema):
    name: str
    slug: str
    price: float
    stock_quantity: int
    low_stock_threshold: int
    is_active: bool
    category_id: int
    sku: str
    is_tagged: bool = False
    tags: list[str] = []
    images: list[CreateProductImageSchema]
    description: str | None = None


class UpdateProductSchema(Schema):
    name: str
    price: float
    stock_quantity: int
    low_stock_threshold: int
    is_active: bool
    category_id: int
    is_tagged: bool = False
    tags: list[str] = []
    images: list[UpdateProductImageSchema]
    description: str | None = None


class MessageResponseSchema(Schema):
    message: str


class ExistenceResponseSchema(Schema):
    exists: bool


class ImageToProductRuquestSchema(Schema):
    image_urls: list[str]


class ImageToProductResponseSchema(Schema):
    name: str
    description: str
    seo_meta_title: str
    tags: list[str]
    attributes: dict
    slug: str
    sku: str
    category: dict | None = None


class ProductDescriptionRequestSchema(Schema):
    category: str
    name: str


class ProductDescriptionResponseSchema(Schema):
    description: str


class ProductTagRequestSchema(Schema):
    category: str
    name: str
    description: Optional[str] = None


class ProductTagResponseSchema(Schema):
    tags: list[str]
