from django.core.management.base import BaseCommand
from apps.catalog.models import Category
from django.utils.text import slugify


class Command(BaseCommand):
    help = "Seeds the catalog with initial categories for ApexStore AI"

    def handle(self, *args, **kwargs):
        # Data following your schema: name, slug, synced, parent_id
        # We define them in order so parents exist before children
        categories_data = [
            # Root Categories
            {"id": 1, "name": "Electronics", "parent_id": None},
            {"id": 4, "name": "Home & Kitchen", "parent_id": None},
            {"id": 10, "name": "Office Supplies", "parent_id": None},
            # Level 1 Children
            {"id": 2, "name": "Computers", "parent_id": 1},
            {"id": 3, "name": "Audio & Video", "parent_id": 1},
            {"id": 7, "name": "Appliances", "parent_id": 4},
            {"id": 8, "name": "Furniture", "parent_id": 10},
            # Level 2 Children (Gaming Gear is ID 5, as requested in your Postman test)
            {"id": 5, "name": "Gaming Gear", "parent_id": 2},
            {"id": 6, "name": "Laptops", "parent_id": 2},
            {"id": 9, "name": "Smart Home", "parent_id": 7},
        ]

        self.stdout.write("Seeding categories...")

        for item in categories_data:
            category, created = Category.objects.update_or_create(
                id=item["id"],
                defaults={
                    "name": item["name"],
                    "slug": slugify(item["name"]),
                    "synced": True,  # Pre-marking as synced for Phase 2 readiness
                    "parent_id": item["parent_id"],
                },
            )

            status = "Created" if created else "Updated"
            self.stdout.write(f"- {item['name']} [{status}]")

        self.stdout.write(self.style.SUCCESS("Successfully seeded 10 categories."))
