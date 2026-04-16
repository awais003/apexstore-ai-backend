from ninja_extra import NinjaExtraAPI
from apps.core.api.api import MediaController
from apps.users.api.api import AuthController
from apps.catalog.api.admin_api import CategoryController, ProductController

api = NinjaExtraAPI()

api.register_controllers(
    AuthController, ProductController, MediaController, CategoryController
)
