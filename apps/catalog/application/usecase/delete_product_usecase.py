from apps.catalog.domain.ports.product_port import ProductPort


class DeleteProductUsecase:

    def __init__(self, product_port: ProductPort) -> None:
        self.product_port = product_port

    def execute(self, product_id: int) -> None:
        self.product_port.delete(product_id=product_id)
