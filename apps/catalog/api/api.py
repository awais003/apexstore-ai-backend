from ninja_extra import api_controller, ControllerBase, route
from ninja_jwt.authentication import JWTAuth
from apps.catalog.infrastracture.adapters.product_adapter import ProductAdapter


@api_controller("", tags=["Products"])
class ProductController(ControllerBase):

    def test(self):
        pass
