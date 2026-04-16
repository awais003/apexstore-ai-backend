from django.db import models
from apps.core.models import SoftDeleteModel
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
import uuid
from django.utils import timezone
from django.conf import settings


class UserRole(models.TextChoices):
    ADMIN = 'admin'
    STAFF = 'staff'
    CUSTOMER = 'customer'


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, role=UserRole.CUSTOMER, **extra_fields):
        if not email:
            raise ValueError("The Email field must be set")
        email = self.normalize_email(email)
        user = self.model(email=email, role=role, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        # Force the role to ADMIN for superusers
        extra_fields.setdefault('role', UserRole.ADMIN)
        return self.create_user(email, password, **extra_fields)

class User(SoftDeleteModel, AbstractBaseUser, PermissionsMixin):
    uid = models.UUIDField(
        default=uuid.uuid4, 
        editable=False, 
        unique=True,
        db_index=True
    )
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=False)
    password = models.CharField(max_length=100)
    role = models.CharField(max_length=10, choices=UserRole.choices, default=UserRole.CUSTOMER, db_index=True)
    is_active = models.BooleanField(default=True) #type: ignore
    date_joined = models.DateTimeField(default=timezone.now)
    
    USERNAME_FIELD = 'email' 
    REQUIRED_FIELDS = []

    objects = UserManager()
    
    def delete(self, **kwargs): # type: ignore
        unique_suffix = uuid.uuid4().hex[:8]
        self.email = f"deleted_{unique_suffix}@apexstore.ai"
        self.username = f"deleted_{unique_suffix}"
        
        self.is_active = False
        
        # Call the SoftDeleteModel logic
        super().delete(**kwargs)


    @property
    def is_staff(self):
        """Standard Django expects is_staff to access the admin panel."""
        return self.role in [UserRole.STAFF, UserRole.ADMIN]

    @property
    def is_superuser(self):
        """Standard Django expects is_superuser for full permissions."""
        return self.role == UserRole.ADMIN

        
    class Meta: # type: ignore
        constraints = [
            # This ensures only one ACTIVE user can have an email.
            # It ignores all the 'deleted_...' emails entirely.
            models.UniqueConstraint(
                fields=['email'], 
                condition=models.Q(is_deleted=False), 
                name='unique_active_email'
            )
        ]

    def __str__(self): # type: ignore
        return self.email


# user address
class AddressType(models.TextChoices):
    BILLING = 'billing'
    SHIPPING = 'shipping'


class Address(SoftDeleteModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='addresses',
    )

    address_type = models.CharField(
        max_length=10,
        choices=AddressType.choices,
        default=AddressType.BILLING,
    )
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)

    # address line
    street_address = models.CharField(max_length=255)
    apartment_suit = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100, default='Pakistan')

    # metadata
    is_default = models.BooleanField(default=False) # type: ignore

    class Meta: # type: ignore
        verbose_name = 'Address'
        verbose_name_plural = 'Addresses'
        ordering = ('-is_default', '-created_at')

    
    def __str__(self):
        return f"{self.name} - {self.city} - {self.address_type}"

    
    def save(self, *args, **kwargs):
        if self.is_default:
            Address.objects.filter(user=self.user, is_default=True).update(is_default=False)
        super().save(*args, **kwargs)
    
    
    
