from apps.catalog.domain.ports.category_port import CategoryPort


class CheckCategoryNameUsecase:

    def __init__(self, category_port: CategoryPort) -> None:
        self.category_port = category_port

    def execute(self, name: str) -> bool:
        return self.category_port.exists_by_name(name)
