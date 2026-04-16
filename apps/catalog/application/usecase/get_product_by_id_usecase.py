from apps.catalog.domain.entities.product import Product
from apps.catalog.domain.ports.product_port import ProductPort
import logging

logger = logging.getLogger(__name__)


class GetProductByIdUsecase:

    def __init__(self, product_port: ProductPort) -> None:
        self.product_port = product_port

    def execute(self, product_id: int) -> Product:
        product = self.product_port.get_by_id(product_id)

        logger.info(f"${product.to_dict()}")

        return product
