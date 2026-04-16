from apps.catalog.domain.ports.product_port import ProductPort


class CheckSkuUsecase:

    def __init__(self, product_port: ProductPort) -> None:
        self.product_port = product_port

    def execute(self, sku: str) -> bool:
        return self.product_port.exists_by_sku(sku=sku)
