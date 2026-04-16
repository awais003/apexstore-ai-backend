from django.db import models

RESOURCE_MAP = {
    "product": {
        "app": "catalog",
        "model": "Product",
        "allowed_fields": {
            "stock": ("stock_quantity", models.IntegerField()),
            "sales": ("metadata__sales", models.IntegerField()),
            "price": ("price", models.FloatField()),
            "is_active": ("is_active", models.BooleanField()),
            "id": ("id", models.IntegerField()),
            "created_at": ("created_at", models.DateTimeField()),
            "updated_at": ("updated_at", models.DateTimeField()),
            "name": ("name", models.CharField()),
            "slug": ("slug", models.CharField()),
            "description": ("description", models.TextField()),
            "price": ("price", models.FloatField()),
            "sku": ("sku", models.CharField()),
            "low_stock_threshold": ("low_stock_threshold", models.IntegerField()),
            "is_indexed": ("is_indexed", models.BooleanField()),
            "is_tagged": ("is_tagged", models.BooleanField()),
            "category__name": ("category__name", models.TextField()),
            "category_id": ("category_id", models.IntegerField()),
            "images": ("images__image", models.CharField()),
        },
    },
    "order": {
        "app": "orders",
        "model": "Order",
        "allowed_fields": {
            "id": ("id", models.IntegerField()),
            "created_at": ("created_at", models.DateTimeField()),
            "updated_at": ("updated_at", models.DateTimeField()),
            "order_number": ("order_number", models.IntegerField()),
            "status": ("status", models.CharField()),
            "total": ("total_amount", models.FloatField()),
            "shipping_address": ("shipping_address", models.CharField()),
            "address": ("shipping_address", models.CharField()),
            "notes": ("order_notes", models.TextField()),
            "order_notes": ("order_notes", models.TextField()),
            "user_id": ("user_id", models.IntegerField()),
            "user__name": ("user__name", models.CharField()),
            "items__product__supplier__name": (
                "items__product__supplier__name",
                models.CharField(),
            ),
            "items__product__suplier__business_name": (
                "items__product__suplier__business_name",
                models.CharField(),
            ),
        },
    },
}
