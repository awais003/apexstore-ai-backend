from django.db import transaction
from django.db import models
from django.db.models.aggregates import Min
from apps.core.models import SoftDeleteModel
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator


class Supplier(SoftDeleteModel):
    business_name = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20)
    address = models.CharField(max_length=255, blank=True)
    website = models.URLField(blank=True)
    lead_time_days = models.PositiveIntegerField(default=7, help_text="Average days it takes for this supplier to deliver goods") # type: ignore
    

    class Meta: # type: ignore
        verbose_name = "Supplier"
        verbose_name_plural = "Suppliers"
        ordering = ["business_name"]


    def __str__(self) -> str:
        return self.business_name # type: ignore


class Category(SoftDeleteModel):
    parent = models.ForeignKey(
        "self", 
        on_delete=models.SET_NULL,
        null=True, 
        blank=True,
        related_name="children",
    )

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    synced = models.BooleanField(default=False) # type: ignore

    image = models.ImageField(
        upload_to='categories/%Y/%m/',
        blank=True,
        null=True,
        help_text="Category thumbnail or icon",
    )

    class Meta: # type: ignore
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ["name"]


    def __str__(self) -> str:
        full_path = [self.name]
        p = self.parent
        while p is not None:
            full_path.append(p.name)
            p = p.parent # type: ignore
        return ' > '.join(full_path[::-1]) # type: ignore


class Product(SoftDeleteModel):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    sku = models.CharField(max_length=50, unique=True, verbose_name="SKU")
    stock_quantity = models.PositiveIntegerField(default=0) # type: ignore
    low_stock_threshold = models.PositiveIntegerField(default=10) # type: ignore
    is_active = models.BooleanField(default=True) # type: ignore
    is_indexed = models.BooleanField(default=False) # type: ignore
    is_tagged = models.BooleanField(default=False) # type: ignore
    
    supplier = models.ForeignKey(
        'Supplier',
        on_delete=models.SET_NULL,
        null=True,
        related_name='products',
    )
    category = models.ForeignKey(
        'Category',
        on_delete=models.SET_NULL,
        null=True,
        related_name='products',
    )  


    class Meta: # type: ignore
        verbose_name = "Product"
        verbose_name_plural = "Products"
        ordering = ["-created_at"] 

    def __str__(self) -> str:
        return f"{self.name} ({self.sku})" # type: ignore


class ProductImage(SoftDeleteModel):
    product = models.ForeignKey(
        'Product',
        on_delete=models.CASCADE,
        related_name='images',
    )
    image = models.ImageField(
        upload_to='products/%Y/%m/',
        help_text="Product image",
    )

    alt_text = models.CharField(max_length=255, blank=True,help_text="For SEO and Accessibility")
    is_feature = models.BooleanField(default=False, help_text="Primary image for the product") # type: ignore

    class Meta: # type: ignore
        verbose_name = "Product Image"
        verbose_name_plural = "Product Images"
        ordering = ['is_feature', "-created_at"]

    def save(self, *args, **kwargs):
        # if this is first image then image make it feature image
        if not ProductImage.objects.filter(product=self.product).exists():
            self.is_feature = True

        # if this image is feature image then make other images non feature
        if self.is_feature:
            with transaction.atomic(): # type: ignore
                ProductImage.objects.filter(
                    product=self.product,
                    is_feature=True
                ).exclude(pk=self.pk).update(is_feature=False)
                
        super().save(*args, **kwargs)


class Wishlist(SoftDeleteModel):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='wishlist',
    )
    products = models.ManyToManyField(
        'Product',
        through='WishlistItem',
        related_name='wishlisted_by',
    )

    def __str__(self) -> str:
        return f"Wishlist: {self.user.email}" # type: ignore

class WishlistItem(models.Model):
    wishlist = models.ForeignKey(
        'Wishlist',
        on_delete=models.CASCADE,
    )
    product = models.ForeignKey(
        'Product',
        on_delete=models.CASCADE,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    note = models.TextField(max_length=255, blank=True, null=True)

    class Meta: # type: ignore
        unique_together = ('wishlist', 'product')
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f"{self.product.name} in {self.wishlist.user.email} Wishlist" # type: ignore


class ProductReview(SoftDeleteModel):
    order_item = models.OneToOneField(
        'orders.OrderItem',
        on_delete=models.CASCADE,
        related_name='review',
        null=True,
        blank=True,
    )
    product = models.ForeignKey(
        'Product',
        on_delete=models.CASCADE,
        related_name='reviews',
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews',
    )
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comment = models.TextField(blank=True)
    is_verified_purchase = models.BooleanField(default=True) # type:ignore

    class Meta: # type: ignore
        unique_together = ('order_item', 'user')
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f"{self.product.name} Review by {self.user.email}" # type: ignore
