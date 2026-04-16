from apps.catalog.api.schema.product_schema import ProductTagRequestSchema
from apps.catalog.domain.ports.ai_gateway_port import AIGatewayPort


class GenerateProductTagUsecase:

    def __init__(self, ai_gateway: AIGatewayPort) -> None:
        self.ai_gateway = ai_gateway

    def execute(self, command: ProductTagRequestSchema) -> list[str]:
        # get tags from ai
        tags = self.ai_gateway.get_product_tags(
            name=command.name, category=command.category, description=command.category
        )

        return tags
