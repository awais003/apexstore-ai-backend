from apps.catalog.domain.entities.category import Category
from apps.catalog.domain.ports.category_port import CategoryPort


class GetCategoryByIdUsecase:

    def __init__(self, category_port: CategoryPort) -> None:
        self.category_port = category_port

    def execute(self, category_id: int) -> Category:
        return self.category_port.get_by_id(category_id)
