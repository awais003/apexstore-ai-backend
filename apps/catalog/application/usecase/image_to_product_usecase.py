from ast import Dict
from typing import List

from apps.catalog.domain.ports.ai_gateway_port import AIGatewayPort
from apps.catalog.domain.ports.category_port import CategoryPort
from apps.catalog.domain.ports.product_port import ProductPort


class ImageToProductUsecase:

    def __init__(self, ai_gateway: AIGatewayPort, category_port: CategoryPort) -> None:
        self.ai_gateway = ai_gateway
        self.category_port = category_port

    def execute(self, image_urls: List[str]) -> dict:
        # 1. get all categories
        categories = self.category_port.get_all_categories()

        # 2. call ai api to convert image to product
        result = self.ai_gateway.get_product_from_image(
            image_urls=image_urls,
            categories=[{"id": cat.id, "name": cat.name} for cat in categories],
        )

        return result
