import pytest
from apps.documents.models import CaseDocument, DocumentCategory

@pytest.mark.django_db
def test_case_document_defaults(sample_case, role_users):
    doc = CaseDocument.objects.create(case=sample_case, title="NDA", category=DocumentCategory.CONTRACT, uploaded_by=role_users["lawyer1"])
    assert doc.current_version == 1
    assert "(v1)" in str(doc)
