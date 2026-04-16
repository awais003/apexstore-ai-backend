from django.db import models
from django.utils import timezone
from django.conf import settings


class SoftDeleteQuerySet(models.QuerySet):
    def delete(self):
        # Bulk delete: User.objects.filter(is_active=False).delete()
        return super().update(is_deleted=True, deleted_at=timezone.now())

    def hard_delete(self):
        return super().delete()


class SoftDeleteManager(models.Manager):
    def get_queryset(self):
        # Logic: Always exclude deleted items from standard queries
        return SoftDeleteQuerySet(self.model, using=self._db).filter(is_deleted=False)


class SoftDeleteModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_deleted = models.BooleanField(default=False, db_index=True)  # type: ignore
    deleted_at = models.DateTimeField(null=True, blank=True, editable=False)

    metadata = models.JSONField(
        default=dict,
        blank=True,
        help_text="AI-generated tags, technical specs, or SEO data",
    )

    objects = SoftDeleteManager()
    all_objects = models.Manager()  # Backdoor for Admin/AI logs

    class Meta:  # type: ignore
        abstract = True

    def delete(self, **kwargs):  # type: ignore
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save()

    def restore(self):
        self.is_deleted = False
        self.deleted_at = None
        self.save()


class ActivityLog(models.Model):
    class Status(models.TextChoices):
        COMPLETED = "completed"
        FAILED = "failed"
        PENDING = "pending"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    action = models.CharField(max_length=255)
    model_name = models.CharField(max_length=100)
    object_id = models.CharField(max_length=50)
    changes = models.JSONField(default=dict, blank=True)
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PENDING
    )
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:  # type: ignore
        ordering = ["-created_at"]


class AILog(models.Model):
    agent_name = models.CharField(max_length=100)
    prompt_text = models.TextField()
    ai_response = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    tokens_used = models.IntegerField(default=0)  # type: ignore
    latency_ms = models.IntegerField(default=0)  # type: ignore

    metadata = models.JSONField(
        default=dict,
        blank=True,
    )

    class Meta:  # type: ignore
        ordering = ["-created_at"]
