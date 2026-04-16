from apps.core.models import SoftDeleteModel
from django.db import models
from django.conf import settings
import uuid

class Cart(SoftDeleteModel):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='cart',
    )

    class Meta: # type: ignore
        verbose_name = "Cart"

    def __str__(self):
        return f"Cart of {self.user.name}"


class CartItem(models.Model):
    cart = models.ForeignKey(
        'Cart', 
        on_delete=models.CASCADE, 
        related_name='items',
    )
    product = models.ForeignKey(
        'catalog.Product', 
        on_delete=models.CASCADE,
    )
    quantity = models.PositiveIntegerField(default=1) # type: ignore

    class Meta: # type: ignore
        verbose_name = "Cart Item"

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"


class Order(SoftDeleteModel):
    class OrderStatus(models.TextChoices):
        PENDING = 'pending'
        CANCELLED = 'cancelled'
        PAID = 'paid'
        SHIPPED = 'shipped'
        DELIVERED = 'delivered'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='orders',
    )

    order_number = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
    )
    status = models.CharField(
        max_length=20,
        choices=OrderStatus.choices,
        default=OrderStatus.PENDING,
    )
    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )
    shipping_address = models.TextField()
    order_notes = models.JSONField(default=dict, blank=True)

    class Meta: # type: ignore
        verbose_name = "Order"
        verbose_name_plural = "Orders"
        ordering = ['-created_at']

    def __str__(self):
        return f"Order {self.order_number}"

class OrderItem(models.Model):
    order = models.ForeignKey(
        'Order',
        on_delete=models.CASCADE,
        related_name='items',
    )
    product = models.ForeignKey(
        'catalog.Product',
        on_delete=models.CASCADE,
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )
    quantity = models.PositiveIntegerField()

    class Meta: # type: ignore
        verbose_name = "Order Item"

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"


class Payment(SoftDeleteModel):
    class PaymentMethod(models.TextChoices):
        COD = 'cod'
        STRIPE = 'stripe'
        PAYPAL = 'paypal'

    class PaymentStatus(models.TextChoices):
        PENDING = 'pending'
        COMPLETED = 'completed'
        FAILED = 'failed'
        REFUNDED = 'refunded'
        
    order = models.ForeignKey(
        'Order',
        on_delete=models.CASCADE,
        related_name='payments',
    )
    payment_method = models.CharField(
        max_length=20,
        choices=PaymentMethod.choices,
        default=PaymentMethod.PAYPAL,
    )
    status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING,
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )
    transaction_id = models.CharField(
        max_length=256,
        unique=True,
    )
    provider_response = models.JSONField(default=dict, blank=True)

    class Meta: # type: ignore
        verbose_name = "Payment"
        verbose_name_plural = "Payments"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Payment {self.transaction_id} - {self.status}"
        
        