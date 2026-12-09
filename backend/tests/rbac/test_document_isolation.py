import pytest
from apps.documents.models import CaseDocument

@pytest.mark.django_db
def test_internal_document_hidden_from_client(auth_client, role_users, sample_case):
    doc = CaseDocument.objects.create(case=sample_case, title="Internal Memo", is_internal_only=True, uploaded_by=role_users["lawyer1"])
    res = auth_client(role_users["client1"]).get(f"/api/v1/documents/{doc.id}/")
    assert res.status_code in (403, 404)
