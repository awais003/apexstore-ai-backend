from apps.catalog.domain.ports.category_port import CategoryPort


class CheckCategorySlugUsecase:

    def __init__(self, category_port: CategoryPort) -> None:
        self.category_port = category_port

    def execute(self, slug: str) -> bool:
        return self.category_port.check_slug(slug)
