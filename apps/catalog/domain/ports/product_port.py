from abc import ABC, abstractmethod
from typing import List
from apps.catalog.domain.entities.product import Product


class ProductPort(ABC):

    @abstractmethod
    def get_by_ids(self, ids: List[int]) -> List[Product]:
        pass

    @abstractmethod
    def bulk_update_tags(self, updates: List[dict]) -> int:
        pass

    @abstractmethod
    def bulk_mark_indexed(self, updates: List[int]) -> int:
        pass

    @abstractmethod
    def mark_event_processed(self, event_id: str):
        pass

    @abstractmethod
    def get_all_managed_products(self, page: int, page_size: int):
        pass

    @abstractmethod
    def exists_by_sku(self, sku: str) -> bool:
        pass

    @abstractmethod
    def exists_by_slug(self, slug: str) -> bool:
        pass

    @abstractmethod
    def save(self, product: Product) -> Product:
        pass

    @abstractmethod
    def get_by_id(self, product_id: int) -> Product:
        pass

    @abstractmethod
    def delete(self, product_id: int) -> None:
        pass
