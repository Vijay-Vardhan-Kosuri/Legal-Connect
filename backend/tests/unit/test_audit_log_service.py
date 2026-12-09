import pytest
from apps.audit.services import log_audit_event
from apps.audit.models import AuditLog

@pytest.mark.django_db
def test_log_audit_event_creates_record(role_users):
    log = log_audit_event(actor=role_users["admin"], action="TEST_EVENT", resource_type="Case", resource_id="LC-1")
    assert AuditLog.objects.filter(id=log.id).exists()
