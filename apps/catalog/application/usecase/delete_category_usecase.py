from httpx import delete

from apps.catalog.domain.ports.category_port import CategoryPort


class DeleteCategoryUsecase:

    def __init__(self, category_port: CategoryPort) -> None:
        self.category_port = category_port

    def execute(self, category_id: int) -> None:
        self.category_port.delete(category_id)
