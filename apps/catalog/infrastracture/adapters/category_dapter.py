from sqlite3 import IntegrityError

from django.db import transaction

from apps.catalog.domain.entities.category import Category
from apps.catalog.domain.ports.category_port import CategoryPort
from apps.catalog.models import Category as CategoryORM
from apps.core.exceptions import DomainValidationError, NotFoundError


class CategoryAdapter(CategoryPort):

    def get_all_categories(self) -> list[Category]:
        categories = CategoryORM.objects.all()
        return [Category.from_orm(cat) for cat in categories]

    def get_by_id(self, category_id: int) -> Category:
        try:
            category = CategoryORM.objects.get(id=category_id)
            return Category.from_orm(category)
        except CategoryORM.DoesNotExist as e:
            raise NotFoundError("Category not found")

    def save(self, category: Category) -> Category:
        try:
            with transaction.atomic():
                category_orm, _ = CategoryORM.objects.update_or_create(
                    id=category.id,
                    defaults={
                        "name": category.name,
                        "slug": category.slug,
                        "description": category.description,
                        "image": category.image.path if category.image else None,
                    },
                )
            category.id = category_orm.id
            return category
        except IntegrityError as e:
            raise DomainValidationError(str(e)) from e

    def delete(self, category_id: int) -> None:
        try:
            CategoryORM.objects.filter(id=category_id).delete()
        except CategoryORM.DoesNotExist:
            raise NotFoundError("Category not found with given id")

    def exists_by_name(self, name: str) -> bool:
        return CategoryORM.objects.filter(name=name).exists()

    def check_slug(self, slug: str) -> bool:
        return CategoryORM.objects.filter(slug=slug).exists()
