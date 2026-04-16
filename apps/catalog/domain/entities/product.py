from apps.catalog.domain.entities.category import Category
from apps.core.domain.entities.entity import Entity
from apps.core.exceptions import DomainValidationError
from dataclasses import asdict


class ProductImage(Entity):

    def __init__(
        self,
        path: str,
        alt_text: str | None = None,
        is_feature: bool = False,
        id: int | None = None,
    ):
        self.id = id
        self.path = path
        self.alt_text = alt_text
        self.is_feature = is_feature
        self.id = id


class Product(Entity):
    def __init__(
        self,
        name: str,
        slug: str,
        price: float,
        stock_quantity: int,
        low_stock_threshold: int,
        is_active: bool,
        is_indexed: bool = False,
        is_tagged: bool = False,
        tags: list[str] = [],
        images: list[ProductImage] = [],
        sku: str | None = None,
        description: str | None = None,
        ai_score: float | None = None,
        inventory_velocity: str | None = None,
        category_id: int | None = None,
        created_at: str | None = None,
        updated_at: str | None = None,
        id: int | None = None,
        category: Category | None = None,
    ):
        self.name = name
        self.slug = slug
        self.description = description
        self.price = price
        self.sku = sku
        self.stock_quantity = stock_quantity
        self.low_stock_threshold = low_stock_threshold
        self.is_active = is_active
        self.is_indexed = is_indexed
        self.is_tagged = is_tagged
        self.ai_score = ai_score
        self.inventory_velocity = inventory_velocity
        self.category_id = category_id
        self.tags = tags
        self.images = images
        self.created_at = created_at
        self.updated_at = updated_at
        self.id = id
        self.category = category

    def _validate(self):
        self.validate_price()
        self.validate_stock_quantity()

    def validate_price(self):
        if self.price <= 0:
            raise DomainValidationError("Price cannot be 0 or negative")

    def validate_stock_quantity(self):
        if self.stock_quantity < 0:
            raise DomainValidationError("Stock cannot be negative")

    def validate_description(self):
        if not self.description:
            self.description = ""
