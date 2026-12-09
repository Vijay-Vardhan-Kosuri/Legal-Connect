import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from apps.documents.models import CaseDocument

@pytest.mark.django_db
def test_upload_new_document_version(auth_client, role_users, sample_case):
    doc = CaseDocument.objects.create(case=sample_case, title="Contract", uploaded_by=role_users["lawyer1"])
    f = SimpleUploadedFile("contract_v2.pdf", b"%PDF-1.4 v2", content_type="application/pdf")
    res = auth_client(role_users["lawyer1"]).post(f"/api/v1/documents/{doc.id}/new-version/", {"file": f}, format="multipart")
    assert res.status_code == 201
    assert res.data["version_number"] == 2
