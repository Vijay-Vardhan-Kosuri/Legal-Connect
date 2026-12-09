import pytest
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from apps.documents.models import validate_document_file

def test_disallowed_extension_raises_validation_error():
    bad_file = SimpleUploadedFile("malware.exe", b"MZ...", content_type="application/octet-stream")
    with pytest.raises(ValidationError):
        validate_document_file(bad_file)

def test_allowed_pdf_passes_validation():
    good_file = SimpleUploadedFile("brief.pdf", b"%PDF-1.4...", content_type="application/pdf")
    validate_document_file(good_file)
