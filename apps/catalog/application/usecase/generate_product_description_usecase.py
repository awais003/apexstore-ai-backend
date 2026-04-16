from apps.catalog.api.schema.product_schema import ProductDescriptionRequestSchema
from apps.catalog.domain.ports.ai_gateway_port import AIGatewayPort


class GenerateProductDescriptionUsecase:

    def __init__(self, ai_gateway: AIGatewayPort) -> None:
        self.ai_gateway = ai_gateway

    def execute(self, command: ProductDescriptionRequestSchema) -> str:
        # get description from ai
        description = self.ai_gateway.get_product_description(
            name=command.name, category=command.category
        )

        return description
