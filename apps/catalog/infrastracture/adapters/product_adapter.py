from unicodedata import category

from apps.catalog.domain.entities.category import Category
from apps.catalog.domain.ports.product_port import ProductPort
from django.db import transaction
from apps.catalog.models import Product as ProductORM, ProductImage as ProductImageORM
from apps.catalog.domain.entities.product import Product, ProductImage
from typing import List
from apps.core.exceptions import NotFoundError
from django.core.exceptions import ObjectDoesNotExist
from apps.core.exceptions import DomainValidationError
from django.db.utils import IntegrityError
import logging

logger = logging.getLogger(__name__)


class ProductAdapter(ProductPort):

    # FETCH PRODUCTS BY IDS
    def get_by_ids(self, ids) -> List[Product]:
        products = ProductORM.objects.filter(id__in=ids, is_active=True)
        return [
            Product(
                id=p.id,  # type: ignore
                name=p.name,
                description=p.description,
                price=p.price,  # type: ignore
                slug=p.slug,
                sku=p.sku,
                stock_quantity=p.stock_quantity,
                low_stock_threshold=p.low_stock_threshold,
                category_id=p.category_id,  # type: ignore
                is_active=p.is_active,
                is_indexed=p.is_indexed,
                is_tagged=p.is_tagged,
                ai_score=p.metadata.get("ai_score", 0),
                inventory_velocity=p.metadata.get("inventory_velocity", "low"),
                tags=p.metadata.get("tags", []),
            )
            for p in products
        ]

    # BULK UPDATE TAGS
    @transaction.atomic
    def bulk_update_tags(self, updates) -> int:
        product_map = {
            p.id: p  # type: ignore
            for p in ProductORM.objects.filter(
                id__in=[u["product_id"] for u in updates]
            )
        }

        for item in updates:
            product = product_map.get(item["product_id"])
            if not product:
                continue

            product.metadata["ai_tags"] = item["tags"]
            product.is_tagged = True

        ProductORM.objects.bulk_update(product_map.values(), ["metadata", "is_tagged"])

        return len(product_map)

    # BULK MARK INDEXED
    @transaction.atomic
    def bulk_mark_indexed(self, updates) -> int:
        return ProductORM.objects.filter(id__in=updates).update(is_indexed=True)

    def mark_event_processed(self, event_id):
        return super().mark_event_processed(event_id)

    def get_all_managed_products(self, page, page_size):
        products = ProductORM.objects.all().order_by("-created_at")

        return [
            Product(
                id=p.id,  # type: ignore
                name=p.name,
                description=p.description,
                price=p.price,  # type: ignore
                slug=p.slug,
                sku=p.sku,
                stock_quantity=p.stock_quantity,
                low_stock_threshold=p.low_stock_threshold,
                is_active=p.is_active,
                is_indexed=p.is_indexed,
                is_tagged=p.is_tagged,
                ai_score=p.metadata.get("ai_score", 0),
                inventory_velocity=p.metadata.get("inventory_velocity", "low"),
                category_id=p.category_id,  # type: ignore
                tags=p.metadata.get("tags", []),
                created_at=p.created_at,  # type: ignore
                updated_at=p.updated_at,  # type: ignore
                images=[
                    ProductImage(
                        id=img.id,
                        path=img.image,
                        alt_text=img.alt_text,
                        is_feature=img.is_feature,
                    )
                    for img in p.images.all()  # type: ignore
                ],
            )
            for p in products
        ]

    def exists_by_sku(self, sku: str) -> bool:
        return ProductORM.objects.filter(sku=sku).exists()

    def exists_by_slug(self, slug: str) -> bool:
        return ProductORM.objects.filter(slug=slug).exists()

    def save(self, product: Product) -> Product:
        product_orm = ProductORM.objects.filter(id=product.id).first()
        metadata = product_orm.metadata if product_orm and product_orm.metadata else {}
        metadata["tags"] = product.tags
        try:
            with transaction.atomic():
                product_orm, _ = ProductORM.objects.update_or_create(
                    id=product.id,
                    defaults={
                        "name": product.name,
                        "slug": product.slug,
                        "price": product.price,
                        "stock_quantity": product.stock_quantity,
                        "low_stock_threshold": product.low_stock_threshold,
                        "is_active": product.is_active,
                        "category_id": product.category_id,
                        "sku": product.sku,
                        "is_tagged": product.is_tagged,
                        "metadata": metadata,
                        "description": product.description,
                    },
                )

                # 2. Get existing image URLs from DB to compare
                existing_images = ProductImageORM.objects.filter(product=product_orm)
                existing_urls = set(existing_images.values_list("image", flat=True))

                # Incoming URLs from Domain Model
                incoming_urls = {img.path for img in product.images}

                # 3. DELETE images that are no longer in the domain model
                images_to_delete = existing_urls - incoming_urls
                ProductImageORM.objects.filter(
                    product=product_orm, image__in=images_to_delete
                ).delete()

                # 4. UPSERT (Update or Insert) the remaining/new images
                for img in product.images:
                    product_image_orm, _ = ProductImageORM.objects.update_or_create(
                        product=product_orm,
                        image=img.path,
                        defaults={"is_feature": img.is_feature},
                    )
                    img.id = product_image_orm.id  # type: ignore

                product.id = product_orm.id  # type: ignore
                return product
        except IntegrityError as e:
            raise DomainValidationError(str(e))

    def get_by_id(self, product_id: int) -> Product:
        try:
            product_orm = ProductORM.objects.get(id=product_id)
            return Product(
                id=product_orm.id,  # type: ignore
                name=product_orm.name,
                description=product_orm.description,
                price=product_orm.price,  # type: ignore
                slug=product_orm.slug,
                sku=product_orm.sku,
                stock_quantity=product_orm.stock_quantity,
                low_stock_threshold=product_orm.low_stock_threshold,
                is_active=product_orm.is_active,
                is_indexed=product_orm.is_indexed,
                is_tagged=product_orm.is_tagged,
                ai_score=product_orm.metadata.get("ai_score", 0),
                inventory_velocity=product_orm.metadata.get(
                    "inventory_velocity", "low"
                ),
                category_id=product_orm.category_id,  # type: ignore
                tags=product_orm.metadata.get("tags", []),
                created_at=product_orm.created_at,  # type: ignore
                updated_at=product_orm.updated_at,  # type: ignore
                images=[
                    ProductImage(
                        id=img.id,
                        path=img.image,
                        alt_text=img.alt_text,
                        is_feature=img.is_feature,
                    )
                    for img in product_orm.images.all().order_by("-is_feature", "id")  # type: ignore
                ],
                category=(
                    product_orm.category
                    if not None
                    else Category(
                        id=product_orm.category.id,  # type: ignore
                        name=product_orm.category.name,  # type: ignore
                        image=product_orm.category.image,  # type: ignore
                        created_at=product_orm.category.created_at,  # type: ignore
                        updated_at=product_orm.category.updated_at,  # type: ignore
                        slug=product_orm.category.slug,  # type: ignore
                    )
                ),
            )
        except ProductORM.DoesNotExist as e:
            raise NotFoundError("Product not found")

    def delete(self, product_id: int) -> None:
        try:
            ProductORM.objects.filter(id=product_id).delete()
        except ProductORM.DoesNotExist as e:
            raise NotFoundError(str(e)) from e
