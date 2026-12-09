"""AuditLog and SystemSetting models."""
from django.conf import settings
from django.db import models


class AuditLog(models.Model):
    """Immutable security and compliance audit trail."""

    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="audit_logs",
    )
    action = models.CharField(max_length=100, db_index=True)
    resource_type = models.CharField(max_length=80, db_index=True)
    resource_id = models.CharField(max_length=64, blank=True, default="")
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.CharField(max_length=255, blank=True, default="")
    details = models.JSONField(default=dict, blank=True)
    status_code = models.PositiveIntegerField(default=200)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["resource_type", "resource_id"]),
            models.Index(fields=["actor", "created_at"]),
        ]

    def __str__(self):
        return f"[{self.created_at}] {self.action} on {self.resource_type}:{self.resource_id}"


class SystemSetting(models.Model):
    """Configurable platform-level settings managed by Super Admin."""

    key = models.CharField(max_length=100, unique=True, db_index=True)
    value = models.JSONField(default=dict)
    category = models.CharField(max_length=50, default="general", db_index=True)
    description = models.TextField(blank=True, default="")
    is_public = models.BooleanField(default=False)
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="updated_settings",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["category", "key"]

    def __str__(self):
        return f"{self.key} ({self.category})"
