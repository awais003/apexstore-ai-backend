from apps.catalog.api.schema.category_schema import UpdateCategoryRequestSchema
from apps.catalog.domain.entities.category import Category, CategoryImage
from apps.catalog.domain.ports.category_port import CategoryPort
from apps.core.exceptions import DomainValidationError


class UpdateCategoryUsecase:

    def __init__(self, category_port: CategoryPort) -> None:
        self.category_port = category_port

    def execute(
        self, category_id: int, command: UpdateCategoryRequestSchema
    ) -> Category:
        # 1. convert command to entity
        category = self.category_port.get_by_id(category_id=category_id)

        # 2. check name already exists but same category name can be same
        if command.name != category.name:
            if self.category_port.exists_by_name(command.name):
                raise DomainValidationError(
                    "Category already eixsts with provided name"
                )

        # 3. assign values which needs to update
        category.name = command.name
        if command.description is not None:
            category.description = command.description
        if command.image:
            category.image = CategoryImage(path=command.image.path)

        # 4. update category in db
        category = self.category_port.save(category=category)

        return category
