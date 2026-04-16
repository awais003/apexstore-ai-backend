from apps.catalog.api.schema.product_schema import CreateProductSchema
from apps.catalog.domain.ports.product_port import ProductPort
from apps.catalog.domain.entities.product import Product, ProductImage
import logging
from apps.core.exceptions import DomainValidationError

logger = logging.getLogger(__name__)


class CreateProductUsecase:

    def __init__(self, product_port: ProductPort) -> None:
        self.product_port = product_port

    def execute(self, command: CreateProductSchema) -> Product:
        # 1. check product exists by sku and slug
        if self.product_port.exists_by_sku(command.sku):
            raise DomainValidationError("Product exists by provided sku")
        if self.product_port.exists_by_slug(command.slug):
            raise DomainValidationError("Product exists by provided slug")

        # 2. convert data class to product entity
        product = Product(
            name=command.name,
            slug=command.slug,
            price=command.price,
            stock_quantity=command.stock_quantity,
            low_stock_threshold=command.low_stock_threshold,
            is_active=command.is_active,
            category_id=command.category_id,
            sku=command.sku,
            is_tagged=command.is_tagged,
            tags=command.tags,
            description=command.description,
            images=[
                ProductImage(
                    path=img.path,
                    alt_text=img.alt_text,
                    is_feature=img.is_feature,
                )
                for img in command.images
            ],
        )

        # 3. save product
        product = self.product_port.save(product=product)

        return product
