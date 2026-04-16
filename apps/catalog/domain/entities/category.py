from apps.core.domain.entities.entity import Entity
from apps.catalog.models import Category as CategoryORM


class CategoryImage(Entity):

    def __init__(self, path: str) -> None:
        self.path = path


class Category(Entity):

    def __init__(
        self,
        name: str,
        slug: str,
        product_count: int | None = None,
        description: str | None = None,
        image: CategoryImage | None = None,
        id: int | None = None,
    ) -> None:
        self.id = id
        self.name = name
        self.slug = slug
        self.description = description
        self.image = image
        self.product_count = product_count

    @classmethod
    def from_orm(cls, orm_obj: "CategoryORM"):
        return cls(
            id=orm_obj.id,
            name=orm_obj.name,
            slug=orm_obj.slug,
            description=orm_obj.description,
            image=CategoryImage(path=orm_obj.image.url) if orm_obj.image else None,
            product_count=orm_obj.products.count() if orm_obj.products else None,
        )
