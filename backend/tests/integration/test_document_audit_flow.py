import pytest
from django.core.files.uploadedfile import SimpleUploadedFile

@pytest.mark.django_db
def test_document_upload_download_logs_access(auth_client, role_users, sample_case):
    c = auth_client(role_users["lawyer1"])
    f = SimpleUploadedFile("doc.txt", b"hello", content_type="text/plain")
    up = c.post("/api/v1/documents/", {"case": sample_case.id, "title": "Memo", "file": f}, format="multipart")
    doc_id = up.data["id"]
    c.get(f"/api/v1/documents/{doc_id}/download/")
    logs = c.get(f"/api/v1/documents/{doc_id}/access-logs/")
    assert len(logs.data) >= 2
