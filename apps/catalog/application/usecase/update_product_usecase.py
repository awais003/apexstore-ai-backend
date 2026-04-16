from apps.catalog.api.schema.product_schema import UpdateProductSchema
from apps.catalog.domain.ports.product_port import ProductPort
from apps.catalog.domain.entities.product import Product, ProductImage
from apps.core.exceptions import NotFoundError
import logging

logger = logging.getLogger(__name__)


class UpdateProductUsecase:

    def __init__(self, product_port: ProductPort) -> None:
        self.product_port = product_port

    def execute(self, product_id: int, command: UpdateProductSchema) -> Product:
        # 1. get product by id
        product = self.product_port.get_by_id(product_id=product_id)
        if not product:
            raise NotFoundError("Product not found!")

        # 2. convert command object to product entity
        if command.name:
            product.name = command.name
        if command.description:
            product.description = command.description
        product.price = command.price
        product.stock_quantity = command.stock_quantity
        product.low_stock_threshold = command.low_stock_threshold
        product.is_active = command.is_active
        product.category_id = command.category_id
        product.is_tagged = command.is_tagged
        if command.tags:
            product.tags = command.tags

        if command.images:
            product.images = [
                ProductImage(
                    path=img.path,
                    alt_text=img.alt_text,
                    is_feature=img.is_feature,
                    id=img.id,
                )
                for img in command.images
            ]

        # 3. validate rules
        product.validate_price()
        product.validate_stock_quantity()

        logger.info(f"usecase product update: ${product.to_dict()}")

        # 4. save product
        product = self.product_port.save(product=product)

        return product
