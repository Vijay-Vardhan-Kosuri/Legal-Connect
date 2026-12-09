"""Hearing and deadline models."""
from django.conf import settings
from django.db import models


class HearingStatus(models.TextChoices):
    SCHEDULED = "SCHEDULED", "Scheduled"
    IN_PROGRESS = "IN_PROGRESS", "In Progress"
    ADJOURNED = "ADJOURNED", "Adjourned"
    COMPLETED = "COMPLETED", "Completed"
    CANCELLED = "CANCELLED", "Cancelled"


class Hearing(models.Model):
    """Court hearing or formal legal proceeding linked to a Case."""

    case = models.ForeignKey(
        "cases.Case",
        on_delete=models.CASCADE,
        related_name="hearings",
    )
    title = models.CharField(max_length=200)
    hearing_date = models.DateField(db_index=True)
    hearing_time = models.TimeField()
    court_name = models.CharField(max_length=200)
    courtroom = models.CharField(max_length=80, blank=True, default="")
    judge_name = models.CharField(max_length=150, blank=True, default="")
    status = models.CharField(
        max_length=20,
        choices=HearingStatus.choices,
        default=HearingStatus.SCHEDULED,
        db_index=True,
    )
    notes = models.TextField(blank=True, default="")
    outcome = models.TextField(blank=True, default="")
    next_hearing_date = models.DateField(null=True, blank=True)
    reminder_sent = models.BooleanField(default=False)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="scheduled_hearings",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["hearing_date", "hearing_time"]

    def __str__(self):
        return f"{self.title} ({self.hearing_date})"
