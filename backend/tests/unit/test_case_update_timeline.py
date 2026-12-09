import pytest
from apps.cases.models import CaseUpdate, CaseStatus

@pytest.mark.django_db
def test_case_update_creation(sample_case, role_users):
    upd = CaseUpdate.objects.create(case=sample_case, updated_by=role_users["lawyer1"], new_status=CaseStatus.ACTIVE, summary="Active")
    assert upd.new_status == CaseStatus.ACTIVE
