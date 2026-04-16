from ninja_extra import ControllerBase, api_controller, http_post, http_get, route
from ninja_jwt import schema_control
from ninja_jwt.authentication import JWTAuth
from apps.catalog.api.schema.category_schema import (
    Category,
    CreateCategoryRequestSchema,
    GetAllCategoriesResponseSchema,
    UpdateCategoryRequestSchema,
)
from apps.catalog.application.usecase.check_category_name_usecase import (
    CheckCategoryNameUsecase,
)
from apps.catalog.application.usecase.check_category_slug_usecase import (
    CheckCategorySlugUsecase,
)
from apps.catalog.application.usecase.create_category_usecase import (
    CreateCategoryUsecase,
)
from apps.catalog.application.usecase.delete_category_usecase import (
    DeleteCategoryUsecase,
)
from apps.catalog.application.usecase.generate_product_description_usecase import (
    GenerateProductDescriptionUsecase,
)
from apps.catalog.application.usecase.generate_product_tag_usecase import (
    GenerateProductTagUsecase,
)
from apps.catalog.application.usecase.get_all_categories_usecase import (
    GetAllCategoriesUsecase,
)
from apps.catalog.application.usecase.get_category_by_id_usecase import (
    GetCategoryByIdUsecase,
)
from apps.catalog.application.usecase.get_product_by_id_usecase import (
    GetProductByIdUsecase,
)
from apps.catalog.application.usecase.image_to_product_usecase import (
    ImageToProductUsecase,
)
from apps.catalog.application.usecase.update_category_usecase import (
    UpdateCategoryUsecase,
)
from apps.catalog.infrastracture.adapters.category_dapter import CategoryAdapter
from apps.users.auth import AdminAuth
from apps.catalog.application.usecase.get_all_managed_products_usecase import (
    GetAllManagedProductsUsecase,
)
from apps.catalog.infrastracture.adapters.product_adapter import ProductAdapter
from apps.catalog.api.schema.product_schema import (
    ImageToProductResponseSchema,
    ImageToProductRuquestSchema,
    ProductDescriptionRequestSchema,
    ProductDescriptionResponseSchema,
    ProductSchema,
    ProductTagRequestSchema,
    ProductTagResponseSchema,
    TaggingRequestSchema,
    IndexingRequestSchema,
    IndexingResponseSchema,
    TaggingResponseSchema,
)
from ninja.pagination import paginate
from apps.core.domain.entities.entity_pagination import EntityPagination
from apps.core.infrastracture.adapters.httpx_client_adapter import HttpxClientAdapter
from apps.catalog.application.usecase.indexing_usecase import IndexingUsecase
from apps.catalog.application.usecase.tagging_usecase import TaggingUsecase
from django.conf import settings
from apps.core.utils.app_utils import success_response, error_response
from apps.catalog.domain.exceptions import AIServiceError, NoProductsFound
from apps.catalog.infrastracture.adapters.ai_gateway_adapter import AIGatewayAdapter
import logging
from apps.catalog.api.schema.product_schema import (
    CreateProductSchema,
    UpdateProductSchema,
    MessageResponseSchema,
    ExistenceResponseSchema,
)
from apps.catalog.application.usecase.create_product_usecase import CreateProductUsecase
from apps.catalog.application.usecase.update_product_usecase import UpdateProductUsecase
from apps.catalog.application.usecase.delete_product_usecase import DeleteProductUsecase
from apps.catalog.application.usecase.check_sku_usecase import CheckSkuUsecase
from apps.catalog.application.usecase.check_slug_usecase import CheckSlugUsecase
from apps.core.exceptions import AppError


logger = logging.getLogger(__name__)


@api_controller("/admin/products", auth=AdminAuth())
class ProductController(ControllerBase):

    @route.get("/all", response=list[ProductSchema])
    @paginate(EntityPagination)
    def get_all_managed_products(self):
        usecase = GetAllManagedProductsUsecase(product_port=ProductAdapter())
        return usecase.execute()

    @route.post("/indexing")
    def product_indexing(self, data: IndexingRequestSchema):
        usecase = IndexingUsecase(
            product_port=ProductAdapter(),
            ai_gateway=AIGatewayAdapter(
                http_client=HttpxClientAdapter(base_url=settings.AI_URL)
            ),
        )
        try:
            result = usecase.execute(product_ids=data.product_ids)  # type: ignore
            response_schema = IndexingResponseSchema(**result)
            return success_response(data=response_schema.model_dump())
        except (AIServiceError, NoProductsFound) as e:
            return error_response(error=e.to_dict())

    @route.post("/tagging")
    def product_tagging(self, data: TaggingRequestSchema):
        usecase = TaggingUsecase(
            product_port=ProductAdapter(),
            ai_gateway=AIGatewayAdapter(
                http_client=HttpxClientAdapter(base_url=settings.AI_URL)
            ),
        )
        try:
            result = usecase.execute(product_ids=data.product_ids)  # type: ignore
            response_schema = TaggingResponseSchema(**result)
            return success_response(data=response_schema.model_dump())
        except (AIServiceError, NoProductsFound) as e:
            return error_response(error=e.to_dict())

    @route.post("/create")
    def create_product(self, schema: CreateProductSchema):
        usecase = CreateProductUsecase(product_port=ProductAdapter())
        try:
            result = usecase.execute(schema)
            response_schema = ProductSchema(**result.to_dict())  # type: ignore
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())

    @route.post("/update/{product_id}")
    def update_product(self, product_id: int, schema: UpdateProductSchema):
        logger.info(f"schema: ${schema}")
        usecase = UpdateProductUsecase(product_port=ProductAdapter())
        try:
            result = usecase.execute(product_id=product_id, command=schema)
            logger.info(f"update product entity: ${result.to_dict()}")
            response_schema = ProductSchema(**result.to_dict())
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())

    @route.delete("/delete/{product_id}")
    def delete_product(self, product_id: int):
        usecase = DeleteProductUsecase(product_port=ProductAdapter())
        try:
            usecase.execute(product_id=product_id)
            response_schema = MessageResponseSchema(
                message=f"Product delete successfully with id {product_id}"
            )
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())

    @route.get("/check-slug")
    def check_slug(self, slug: str):
        usecase = CheckSlugUsecase(product_port=ProductAdapter())
        try:
            result = usecase.execute(slug=slug)
            response_schema = ExistenceResponseSchema(exists=result)
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())

    @route.get("/check-sku")
    def check_sku(self, sku: str):
        usecase = CheckSkuUsecase(product_port=ProductAdapter())
        try:
            result = usecase.execute(sku=sku)
            response_schema = ExistenceResponseSchema(exists=result)
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())

    @route.post("/from-image")
    def image_to_product(self, schema: ImageToProductRuquestSchema):
        usecase = ImageToProductUsecase(
            ai_gateway=AIGatewayAdapter(
                http_client=HttpxClientAdapter(base_url=settings.AI_URL)
            ),
            category_port=CategoryAdapter(),
        )

        try:
            result = usecase.execute(image_urls=schema.image_urls)
            response_schema = ImageToProductResponseSchema(**result)
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())

    @route.post("/description/generate")
    def generate_description(self, schema: ProductDescriptionRequestSchema):
        usecase = GenerateProductDescriptionUsecase(
            ai_gateway=AIGatewayAdapter(
                http_client=HttpxClientAdapter(base_url=settings.AI_URL)
            )
        )

        try:
            result = usecase.execute(command=schema)
            response_schema = ProductDescriptionResponseSchema(description=result)
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())

    @route.post("/tags/generate")
    def generate_tag(self, schema: ProductTagRequestSchema):
        usecase = GenerateProductTagUsecase(
            ai_gateway=AIGatewayAdapter(
                http_client=HttpxClientAdapter(base_url=settings.AI_URL)
            )
        )

        try:
            result = usecase.execute(command=schema)
            response_schema = ProductTagResponseSchema(tags=result)
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())

    @route.get("/{id}")
    def get_product_by_id(self, id: int):
        usecase = GetProductByIdUsecase(product_port=ProductAdapter())

        try:
            result = usecase.execute(product_id=id)
            response_schema = ProductSchema(**result.to_dict())
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())


@api_controller("/admin/categories", auth=AdminAuth())
class CategoryController(ControllerBase):

    @route.get("/all")
    def get_all_categories(self):
        usecase = GetAllCategoriesUsecase(category_port=CategoryAdapter())
        categories = usecase.execute()
        response_schema = GetAllCategoriesResponseSchema(
            categories=[Category(**cat.to_dict()) for cat in categories]
        )
        return success_response(data=response_schema.model_dump())

    @route.get("/check-name")
    def check_category_name(self, name: str):
        usecase = CheckCategoryNameUsecase(category_port=CategoryAdapter())
        try:
            result = usecase.execute(name=name)
            response_schema = ExistenceResponseSchema(exists=result)
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())

    @route.get("/check-slug")
    def check_category_slug(self, slug: str):
        usecase = CheckCategorySlugUsecase(category_port=CategoryAdapter())
        try:
            result = usecase.execute(slug=slug)
            response_schema = ExistenceResponseSchema(exists=result)
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())

    @route.post("/create")
    def create_category(self, schema: CreateCategoryRequestSchema):
        usecase = CreateCategoryUsecase(category_port=CategoryAdapter())
        try:
            result = usecase.execute(command=schema)
            response_schema = Category(**result.to_dict())
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())

    @route.post("/update/{category_id}")
    def update_category(self, category_id: int, schema: UpdateCategoryRequestSchema):
        usecase = UpdateCategoryUsecase(category_port=CategoryAdapter())
        try:
            result = usecase.execute(category_id=category_id, command=schema)
            response_schema = Category(**result.to_dict())
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())

    @route.get("/{category_id}")
    def get_category_by_id(self, category_id: int):
        usecase = GetCategoryByIdUsecase(category_port=CategoryAdapter())
        try:
            result = usecase.execute(category_id=category_id)
            response_schema = Category(**result.to_dict())
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())

    @route.delete("/delete/{category_id}")
    def delete_category(self, category_id: int):
        usecase = DeleteCategoryUsecase(category_port=CategoryAdapter())
        try:
            usecase.execute(category_id=category_id)
            response_schema = MessageResponseSchema(
                message="Category deleted successfully"
            )
            return success_response(data=response_schema.model_dump())
        except AppError as e:
            return error_response(error=e.to_dict())
