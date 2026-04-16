import logging
from socket import timeout
import httpx
from typing import Any, List, Dict
from django.conf import settings
from apps.catalog.domain.entities.ai_response import AIResponse
from apps.catalog.domain.entities.product import Product
from apps.catalog.domain.ports.ai_gateway_port import AIGatewayPort
from apps.catalog.domain.exceptions import AIServiceError
from apps.core.utils.json_serializer import convert_to_json_serializable
from apps.core.domain.ports.http_client_port import HttpClientPort
from apps.core.exceptions import AppError, DomainValidationError, InvalidAIResponse

logger = logging.getLogger(__name__)


class AIGatewayAdapter(AIGatewayPort):

    def __init__(self, http_client: HttpClientPort):
        self.http_client = http_client

    def trigger_ai_tagging(self, products: List[Product]) -> Dict:
        payload = {"products": [p.to_dict() for p in products], "source": "manual"}
        safe_payload = convert_to_json_serializable(payload)
        logger.info(str(safe_payload))
        response_data = self.http_client.post(
            endpoint="/api/v1/tagging/product", json=safe_payload
        )
        if not response_data["success"]:  # type: ignore
            error = response_data["error"]  # type: ignore
            raise AppError(error["message"])
        return response_data["meta"]  # type: ignore

    def trigger_ai_indexing(self, products: List[Product]) -> Dict:
        payload = {"products": [p.to_dict() for p in products]}
        safe_payload = convert_to_json_serializable(payload)
        response_data = self.http_client.post(
            endpoint="/api/v1/indexing/product", json=safe_payload
        )
        if not response_data["success"]:  # type: ignore
            error = response_data["error"]  # type: ignore
            raise AppError(error["message"])
        return response_data["meta"]  # type: ignore

    def get_product_from_image(
        self, image_urls: List[str], categories: List[Dict[str, Any]]
    ) -> Dict:
        payload = {
            "images": image_urls,
            "categories": categories,
        }
        safe_payload = convert_to_json_serializable(payload)

        json_response = self.http_client.post(
            endpoint="/api/v1/products/from-image", json=safe_payload, timeout=120
        )

        logger.info(f"raw response: {json_response}")

        try:
            ai_response = AIResponse.from_json(json_response)  # type: ignore
            if not ai_response.success:
                error = ai_response.error
                raise AppError(error["message"] if error else "Unexpected error")

            return ai_response.data  # type: ignore
        except Exception as e:
            raise InvalidAIResponse("Invalid AI response format")

    def get_product_description(self, name: str, category: str) -> str:
        payload = {
            "name": name,
            "category": category,
        }
        safe_payload = convert_to_json_serializable(payload)

        json_response = self.http_client.post(
            endpoint="/api/v1/products/description/generate", json=safe_payload
        )

        try:
            ai_response = AIResponse.from_json(json_response)  # type: ignore
            if not ai_response.success:
                error = ai_response.error
                raise AppError(error["message"] if error else "Unexpected error")

            return ai_response.data["description"]  # type: ignore
        except Exception as e:
            raise InvalidAIResponse("Invalid AI response format")

    def get_product_tags(
        self, name: str, category: str, description: str | None = None
    ) -> list[str]:
        payload = {"name": name, "category": category, "description": description}
        safe_payload = convert_to_json_serializable(payload)

        json_response = self.http_client.post(
            endpoint="/api/v1/products/tags/generate", json=safe_payload
        )

        try:
            ai_response = AIResponse.from_json(json_response)  # type: ignore
            if not ai_response.success:
                error = ai_response.error
                raise AppError(error["message"] if error else "Unexpected error")

            return ai_response.data["tags"]  # type: ignore
        except Exception as e:
            raise InvalidAIResponse("Invalid AI response format")
