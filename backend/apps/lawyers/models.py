"""LawyerProfile, LawyerSpecialization, and LawyerCredential models."""
from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class VerificationStatus(models.TextChoices):
    PENDING = "PENDING", "Pending Review"
    APPROVED = "APPROVED", "Approved"
    REJECTED = "REJECTED", "Rejected"


class LawyerSpecialization(models.Model):
    """Practice areas and legal specializations."""

    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    description = models.TextField(blank=True, default="")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class LawyerProfile(models.Model):
    """Professional profile for registered lawyers."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="lawyer_profile",
    )
    bar_registration_number = models.CharField(max_length=80, unique=True, db_index=True)
    headline = models.CharField(max_length=200, blank=True, default="Advocate & Legal Consultant")
    bio = models.TextField(blank=True, default="")
    specializations = models.ManyToManyField(
        LawyerSpecialization,
        related_name="lawyers",
        blank=True,
    )
    years_of_experience = models.PositiveIntegerField(default=1)
    consultation_fee = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=1500.00,
        validators=[MinValueValidator(0)],
    )
    city = models.CharField(max_length=100, default="New Delhi", db_index=True)
    state = models.CharField(max_length=100, blank=True, default="")
    courts_practicing = models.CharField(max_length=255, blank=True, default="High Court")
    languages = models.JSONField(default=list, blank=True)
    offers_online = models.BooleanField(default=True)
    offers_in_person = models.BooleanField(default=True)
    is_available = models.BooleanField(default=True, db_index=True)
    verification_status = models.CharField(
        max_length=20,
        choices=VerificationStatus.choices,
        default=VerificationStatus.PENDING,
        db_index=True,
    )
    verification_notes = models.TextField(blank=True, default="")
    verified_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="verified_lawyers",
    )
    verified_at = models.DateTimeField(null=True, blank=True)
    average_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    total_reviews = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-average_rating", "-years_of_experience"]
        indexes = [
            models.Index(fields=["verification_status", "is_available"]),
            models.Index(fields=["city", "consultation_fee"]),
        ]

    def __str__(self):
        return f"Adv. {self.user.full_name} ({self.bar_registration_number})"


class LawyerCredential(models.Model):
    """Uploaded bar license, degree, or certification documents for lawyer verification."""

    lawyer = models.ForeignKey(
        LawyerProfile,
        on_delete=models.CASCADE,
        related_name="credentials",
    )
    title = models.CharField(max_length=150)
    issuing_authority = models.CharField(max_length=150)
    credential_number = models.CharField(max_length=100, blank=True, default="")
    issued_year = models.PositiveIntegerField(null=True, blank=True)
    document = models.FileField(upload_to="lawyer_credentials/", null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} - {self.lawyer.user.full_name}"
