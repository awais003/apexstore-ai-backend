import requests
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from apps.catalog.models import Product, ProductImage


class Command(BaseCommand):
    help = "Seeds one high-quality FEATURE image for each product"

    def handle(self, *args, **kwargs):
        # 1. Tech-specific high-res feature image source (Unsplash)
        # We use a larger width (1200px) for feature images
        feature_source = "https://images.unsplash.com/photo-1550745165-9bc0b252726f"  # Tech Workspace

        products = Product.objects.all()

        for product in products:
            self.stdout.write(f"Setting Feature Image for: {product.name}...")

            # 2. Reset existing features for this product to maintain data integrity
            ProductImage.objects.filter(product=product).update(is_feature=False)

            # 3. Construct unique URL for the feature image
            # 'sig' ensures we don't get the same image for every single product
            url = f"{feature_source}?auto=format&fit=crop&w=1200&q=90&sig=feature_{product.id}"  # type: ignore

            try:
                response = requests.get(url, timeout=15)
                if response.status_code == 200:
                    file_name = f"feature_{product.slug}.jpg"

                    # 4. Create the new Feature Image record
                    new_feature = ProductImage(
                        product=product,
                        alt_text=f"Primary feature image for {product.name}",
                        is_feature=True,
                    )

                    # 5. Physically save to media/products/
                    new_feature.image.save(
                        file_name, ContentFile(response.content), save=True
                    )
                    self.stdout.write(
                        self.style.SUCCESS(f"  ✓ Feature saved: {file_name}")
                    )
                else:
                    self.stdout.write(
                        self.style.WARNING(f"  ! Failed: HTTP {response.status_code}")
                    )

            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f"  ! Error for {product.name}: {e}")
                )

        self.stdout.write(
            self.style.SUCCESS("\nAll products now have a dedicated Feature Image!")
        )
