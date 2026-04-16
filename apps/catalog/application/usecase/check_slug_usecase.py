from apps.catalog.domain.ports.product_port import ProductPort


class CheckSlugUsecase:

    def __init__(self, product_port: ProductPort) -> None:
        self.product_port = product_port

    def execute(self, slug: str) -> bool:
        return self.product_port.exists_by_slug(slug=slug)
