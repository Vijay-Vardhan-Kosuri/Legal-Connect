"""CaseCategory, Case, CaseAssignment, CaseNote, and CaseUpdate models."""
import uuid
from django.conf import settings
from django.db import models


class CaseStatus(models.TextChoices):
    DRAFT = "DRAFT", "Draft"
    REGISTERED = "REGISTERED", "Registered"
    UNDER_REVIEW = "UNDER_REVIEW", "Under Review"
    ACTIVE = "ACTIVE", "Active"
    PENDING_HEARING = "PENDING_HEARING", "Pending Hearing"
    AWAITING_DOCUMENTS = "AWAITING_DOCUMENTS", "Awaiting Documents"
    RESOLVED = "RESOLVED", "Resolved"
    CLOSED = "CLOSED", "Closed"
    ARCHIVED = "ARCHIVED", "Archived"


class CasePriority(models.TextChoices):
    LOW = "LOW", "Low"
    MEDIUM = "MEDIUM", "Medium"
    HIGH = "HIGH", "High"
    URGENT = "URGENT", "Urgent"


class CaseCategory(models.Model):
    """Legal practice categories (Civil, Criminal, Corporate, etc.)."""

    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    description = models.TextField(blank=True, default="")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Case Categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Case(models.Model):
    """Core legal case record with strict RBAC isolation."""

    case_number = models.CharField(max_length=32, unique=True, db_index=True, editable=False)
    title = models.CharField(max_length=255)
    category = models.ForeignKey(
        CaseCategory,
        on_delete=models.PROTECT,
        related_name="cases",
    )
    subcategory = models.CharField(max_length=120, blank=True, default="")
    description = models.TextField()
    client = models.ForeignKey(
        "clients.ClientProfile",
        on_delete=models.CASCADE,
        related_name="cases",
    )
    primary_lawyer = models.ForeignKey(
        "lawyers.LawyerProfile",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="primary_cases",
    )
    status = models.CharField(
        max_length=30,
        choices=CaseStatus.choices,
        default=CaseStatus.REGISTERED,
        db_index=True,
    )
    priority = models.CharField(
        max_length=20,
        choices=CasePriority.choices,
        default=CasePriority.MEDIUM,
        db_index=True,
    )
    court_name = models.CharField(max_length=200, blank=True, default="")
    opposing_party_name = models.CharField(max_length=200, blank=True, default="")
    opposing_counsel = models.CharField(max_length=200, blank=True, default="")
    opposing_party_notes = models.TextField(blank=True, default="")
    filing_date = models.DateField(null=True, blank=True)
    next_deadline = models.DateField(null=True, blank=True)
    progress_percentage = models.PositiveSmallIntegerField(default=10)
    is_confidential = models.BooleanField(default=True)
    closed_at = models.DateTimeField(null=True, blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="created_cases",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]
        indexes = [
            models.Index(fields=["status", "priority"]),
            models.Index(fields=["client", "status"]),
            models.Index(fields=["primary_lawyer", "status"]),
        ]

    def save(self, *args, **kwargs):
        if not self.case_number:
            self.case_number = f"LC-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.case_number}: {self.title}"


class CaseAssignment(models.Model):
    """Assigns lawyers or legal assistants to a case."""

    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name="assignments")
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="case_assignments",
    )
    role_in_case = models.CharField(
        max_length=40,
        choices=[
            ("LEAD_LAWYER", "Lead Lawyer"),
            ("ASSOCIATE_LAWYER", "Associate Lawyer"),
            ("LEGAL_ASSISTANT", "Legal Assistant / Paralegal"),
        ],
        default="LEGAL_ASSISTANT",
    )
    assigned_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="delegated_case_assignments",
    )
    is_active = models.BooleanField(default=True)
    assigned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("case", "user")

    def __str__(self):
        return f"{self.case.case_number} -> {self.user.email} ({self.role_in_case})"


class CaseNote(models.Model):
    """Internal or client-visible case notes."""

    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name="notes")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="case_notes",
    )
    title = models.CharField(max_length=150)
    content = models.TextField()
    is_internal = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]


class CaseUpdate(models.Model):
    """Timeline of status changes and milestones on a case."""

    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name="updates")
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="case_updates",
    )
    previous_status = models.CharField(max_length=30, blank=True, default="")
    new_status = models.CharField(max_length=30)
    summary = models.CharField(max_length=255)
    details = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
