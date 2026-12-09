"""Notification model for in-app and email alerts."""
from django.conf import settings
from django.db import models


class NotificationType(models.TextChoices):
    APPOINTMENT = "APPOINTMENT", "Appointment"
    CASE_UPDATE = "CASE_UPDATE", "Case Update"
    DOCUMENT = "DOCUMENT", "Document"
    PAYMENT = "PAYMENT", "Payment"
    HEARING = "HEARING", "Hearing"
    VERIFICATION = "VERIFICATION", "Account Verification"
    SYSTEM = "SYSTEM", "System"


class Notification(models.Model):
    """In-app notification delivered to a user."""

    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications",
    )
    notification_type = models.CharField(
        max_length=30,
        choices=NotificationType.choices,
        default=NotificationType.SYSTEM,
        db_index=True,
    )
    title = models.CharField(max_length=200)
    message = models.TextField()
    action_url = models.CharField(max_length=255, blank=True, default="")
    is_read = models.BooleanField(default=False, db_index=True)
    read_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} -> {self.recipient.email}"
