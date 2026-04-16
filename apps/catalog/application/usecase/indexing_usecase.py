from apps.core.domain.ports.http_client_port import HttpClientPort
from apps.catalog.domain.ports.product_port import ProductPort
from typing import List, Dict
from apps.catalog.domain.exceptions import NoProductsFound
from apps.core.utils.json_serializer import convert_to_json_serializable
from apps.core.exceptions import AppError
from apps.catalog.domain.ports.ai_gateway_port import AIGatewayPort


class IndexingUsecase:

    def __init__(self, product_port: ProductPort, ai_gateway: AIGatewayPort):
        self.repository = product_port
        self.ai_gateway = ai_gateway

    def execute(self, product_ids: List[int]) -> Dict:
        # 1. get products
        products = self.repository.get_by_ids(product_ids)

        if not products:
            raise NoProductsFound("Products not found!")

        # 2. send tagging request to ai
        result = self.ai_gateway.trigger_ai_indexing(products=products)

        return result
