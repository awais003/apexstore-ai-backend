from apps.catalog.domain.entities.category import Category
from apps.catalog.domain.ports.category_port import CategoryPort


class GetAllCategoriesUsecase:

    def __init__(self, category_port: CategoryPort) -> None:
        self.category_port = category_port

    def execute(self) -> list[Category]:
        return self.category_port.get_all_categories()
