import pytest
from django.core.files.uploadedfile import SimpleUploadedFile

@pytest.mark.django_db
def test_upload_case_document_api(auth_client, role_users, sample_case):
    f = SimpleUploadedFile("evidence.pdf", b"%PDF-1.4 content", content_type="application/pdf")
    res = auth_client(role_users["lawyer1"]).post("/api/v1/documents/", {"case": sample_case.id, "title": "Exhibit A", "category": "EVIDENCE", "file": f}, format="multipart")
    assert res.status_code == 201
    assert res.data["current_version"] == 1
