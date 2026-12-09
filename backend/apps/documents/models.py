"""CaseDocument, DocumentVersion, and DocumentAccessLog models."""
import os
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


def validate_document_file(value):
    ext = os.path.splitext(value.name)[1].lower()
    if ext not in settings.ALLOWED_DOCUMENT_EXTENSIONS:
        raise ValidationError(
            f"Unsupported file extension '{ext}'. Allowed: {', '.join(settings.ALLOWED_DOCUMENT_EXTENSIONS)}"
        )
    if value.size > settings.MAX_UPLOAD_SIZE_BYTES:
        raise ValidationError(f"File exceeds maximum size of {settings.MAX_UPLOAD_SIZE_MB} MB.")


class DocumentCategory(models.TextChoices):
    AGREEMENT = "AGREEMENT", "Agreement"
    COURT_NOTICE = "COURT_NOTICE", "Court Notice"
    EVIDENCE = "EVIDENCE", "Evidence"
    AFFIDAVIT = "AFFIDAVIT", "Affidavit"
    CONTRACT = "CONTRACT", "Contract"
    LEGAL_NOTICE = "LEGAL_NOTICE", "Legal Notice"
    IDENTITY_DOC = "IDENTITY_DOC", "Identity Document"
    CASE_REPORT = "CASE_REPORT", "Case Report"


class CaseDocument(models.Model):
    """Confidential legal document linked to a Case."""

    case = models.ForeignKey(
        "cases.Case",
        on_delete=models.CASCADE,
        related_name="documents",
    )
    title = models.CharField(max_length=200)
    category = models.CharField(
        max_length=30,
        choices=DocumentCategory.choices,
        default=DocumentCategory.CASE_REPORT,
        db_index=True,
    )
    description = models.TextField(blank=True, default="")
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="uploaded_documents",
    )
    current_version = models.PositiveIntegerField(default=1)
    is_internal_only = models.BooleanField(default=False)
    explicit_shared_users = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="explicitly_shared_documents",
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self):
        return f"{self.title} (v{self.current_version})"


class DocumentVersion(models.Model):
    """Immutable version record for a CaseDocument."""

    document = models.ForeignKey(
        CaseDocument,
        on_delete=models.CASCADE,
        related_name="versions",
    )
    version_number = models.PositiveIntegerField()
    file = models.FileField(
        upload_to="case_documents/%Y/%m/",
        validators=[validate_document_file],
    )
    file_name = models.CharField(max_length=255)
    file_size = models.PositiveBigIntegerField(default=0)
    mime_type = models.CharField(max_length=120, blank=True, default="")
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
    )
    change_notes = models.CharField(max_length=255, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("document", "version_number")
        ordering = ["-version_number"]


class DocumentAccessLog(models.Model):
    """Tracks every view or download of a confidential case document."""

    document = models.ForeignKey(
        CaseDocument,
        on_delete=models.CASCADE,
        related_name="access_logs",
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
    )
    action = models.CharField(
        max_length=20,
        choices=[("VIEW", "View"), ("DOWNLOAD", "Download"), ("UPLOAD", "Upload")],
        default="VIEW",
    )
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    accessed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-accessed_at"]
