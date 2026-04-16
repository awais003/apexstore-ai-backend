from abc import ABC, abstractmethod
from typing import Any, List, Dict, Optional
from apps.catalog.domain.entities.product import Product


class AIGatewayPort(ABC):

    @abstractmethod
    def trigger_ai_tagging(self, products: List[Product]) -> Dict:
        pass

    @abstractmethod
    def trigger_ai_indexing(self, products: List[Product]) -> Dict:
        pass

    @abstractmethod
    def get_product_from_image(
        self, image_urls: List[str], categories: List[Dict[str, Any]]
    ) -> Dict:
        pass

    @abstractmethod
    def get_product_description(self, name: str, category: str) -> str:
        pass

    @abstractmethod
    def get_product_tags(
        self, name: str, category: str, description: Optional[str] = None
    ) -> list[str]:
        pass
