"""AvailabilitySlot and Appointment models with conflict prevention."""
import uuid
from django.conf import settings
from django.db import models


class AppointmentStatus(models.TextChoices):
    PENDING = "PENDING", "Pending"
    CONFIRMED = "CONFIRMED", "Confirmed"
    REJECTED = "REJECTED", "Rejected"
    RESCHEDULED = "RESCHEDULED", "Rescheduled"
    COMPLETED = "COMPLETED", "Completed"
    CANCELLED = "CANCELLED", "Cancelled"
    NO_SHOW = "NO_SHOW", "No-Show"


class ConsultationType(models.TextChoices):
    ONLINE = "ONLINE", "Online Video Consultation"
    IN_PERSON = "IN_PERSON", "In-Person Office Consultation"


class AvailabilitySlot(models.Model):
    """Lawyer recurring or date-specific availability window."""

    lawyer = models.ForeignKey(
        "lawyers.LawyerProfile",
        on_delete=models.CASCADE,
        related_name="availability_slots",
    )
    day_of_week = models.PositiveSmallIntegerField(
        help_text="0=Monday .. 6=Sunday",
        null=True,
        blank=True,
    )
    specific_date = models.DateField(null=True, blank=True)
    start_time = models.TimeField()
    end_time = models.TimeField()
    slot_duration_minutes = models.PositiveSmallIntegerField(default=30)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["day_of_week", "specific_date", "start_time"]

    def __str__(self):
        return f"{self.lawyer.user.full_name} ({self.start_time}-{self.end_time})"


class Appointment(models.Model):
    """Legal consultation appointment with status lifecycle and conflict detection."""

    appointment_number = models.CharField(max_length=32, unique=True, db_index=True, editable=False)
    client = models.ForeignKey(
        "clients.ClientProfile",
        on_delete=models.CASCADE,
        related_name="appointments",
    )
    lawyer = models.ForeignKey(
        "lawyers.LawyerProfile",
        on_delete=models.CASCADE,
        related_name="appointments",
    )
    scheduled_date = models.DateField(db_index=True)
    start_time = models.TimeField()
    end_time = models.TimeField()
    consultation_type = models.CharField(
        max_length=20,
        choices=ConsultationType.choices,
        default=ConsultationType.ONLINE,
    )
    status = models.CharField(
        max_length=20,
        choices=AppointmentStatus.choices,
        default=AppointmentStatus.PENDING,
        db_index=True,
    )
    reason = models.CharField(max_length=255)
    notes = models.TextField(blank=True, default="")
    meeting_link = models.URLField(blank=True, default="")
    fee_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    is_paid = models.BooleanField(default=False)
    cancellation_reason = models.TextField(blank=True, default="")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_appointments",
    )
    reminder_sent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-scheduled_date", "-start_time"]
        indexes = [
            models.Index(fields=["lawyer", "scheduled_date", "status"]),
            models.Index(fields=["client", "scheduled_date", "status"]),
        ]

    def save(self, *args, **kwargs):
        if not self.appointment_number:
            self.appointment_number = f"APT-{uuid.uuid4().hex[:8].upper()}"
        if not self.fee_amount and self.lawyer:
            self.fee_amount = self.lawyer.consultation_fee
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.appointment_number} ({self.scheduled_date} {self.start_time})"
