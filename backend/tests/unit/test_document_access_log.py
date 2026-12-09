import pytest
from apps.documents.models import CaseDocument, DocumentAccessLog

@pytest.mark.django_db
def test_document_access_log_creation(sample_case, role_users):
    doc = CaseDocument.objects.create(case=sample_case, title="Affidavit", uploaded_by=role_users["lawyer1"])
    log = DocumentAccessLog.objects.create(document=doc, user=role_users["lawyer1"], action="DOWNLOAD")
    assert log.action == "DOWNLOAD"
