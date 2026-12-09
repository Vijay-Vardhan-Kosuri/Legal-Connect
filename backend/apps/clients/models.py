"""ClientProfile, LegalAssistantProfile, and SupportTicket models."""
from django.conf import settings
from django.db import models


class ClientProfile(models.Model):
    """Profile for legal service clients."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="client_profile",
    )
    company_name = models.CharField(max_length=150, blank=True, default="")
    occupation = models.CharField(max_length=120, blank=True, default="")
    city = models.CharField(max_length=100, blank=True, default="")
    state = models.CharField(max_length=100, blank=True, default="")
    emergency_contact_name = models.CharField(max_length=120, blank=True, default="")
    emergency_contact_phone = models.CharField(max_length=20, blank=True, default="")
    preferred_consultation_mode = models.CharField(
        max_length=20,
        choices=[("ONLINE", "Online"), ("IN_PERSON", "In-Person")],
        default="ONLINE",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Client: {self.user.full_name}"


class LegalAssistantProfile(models.Model):
    """Profile for Legal Assistant / Paralegal linked to supervising lawyers."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="legal_assistant_profile",
    )
    supervising_lawyer = models.ForeignKey(
        "lawyers.LawyerProfile",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assistants",
    )
    qualification = models.CharField(max_length=150, blank=True, default="Paralegal")
    department = models.CharField(max_length=120, blank=True, default="Litigation Support")
    can_schedule_appointments = models.BooleanField(default=True)
    can_manage_documents = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Paralegal: {self.user.full_name}"


class SupportTicket(models.Model):
    """User support requests managed by Admin."""

    class TicketStatus(models.TextChoices):
        OPEN = "OPEN", "Open"
        IN_PROGRESS = "IN_PROGRESS", "In Progress"
        RESOLVED = "RESOLVED", "Resolved"
        CLOSED = "CLOSED", "Closed"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="support_tickets",
    )
    subject = models.CharField(max_length=200)
    category = models.CharField(max_length=80, default="General")
    description = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=TicketStatus.choices,
        default=TicketStatus.OPEN,
        db_index=True,
    )
    priority = models.CharField(
        max_length=20,
        choices=[("LOW", "Low"), ("MEDIUM", "Medium"), ("HIGH", "High")],
        default="MEDIUM",
    )
    assigned_admin = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_support_tickets",
    )
    resolution_notes = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Ticket #{self.id}: {self.subject}"
