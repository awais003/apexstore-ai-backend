from apps.catalog.api.schema.category_schema import CreateCategoryRequestSchema
from apps.catalog.domain.entities.category import Category, CategoryImage
from apps.catalog.domain.ports.category_port import CategoryPort
from apps.core.exceptions import DomainValidationError


class CreateCategoryUsecase:

    def __init__(self, category_port: CategoryPort) -> None:
        self.category_port = category_port

    def execute(self, command: CreateCategoryRequestSchema) -> Category:
        # 1. convert command to entity
        category = Category(
            name=command.name,
            slug=command.slug,
            description=command.description,
            image=CategoryImage(path=command.image.path),
        )

        # 2. check category exists by name
        if self.category_port.exists_by_name(category.name):
            raise DomainValidationError("Category already exists by name")

        # 3. save category
        category = self.category_port.save(category)

        return category
