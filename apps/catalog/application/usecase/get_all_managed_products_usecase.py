from apps.catalog.domain.ports.product_port import ProductPort


class GetAllManagedProductsUsecase:
    def __init__(self, product_port: ProductPort):
        self.product_port = product_port

    def execute(self, page: int = 1, page_size: int = 10):
        return self.product_port.get_all_managed_products(page, page_size)
