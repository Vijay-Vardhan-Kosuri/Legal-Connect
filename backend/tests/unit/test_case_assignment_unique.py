import pytest
from django.db import IntegrityError
from apps.cases.models import CaseAssignment

@pytest.mark.django_db
def test_case_assignment_unique_constraint(sample_case, role_users):
    with pytest.raises(IntegrityError):
        CaseAssignment.objects.create(case=sample_case, user=role_users["paralegal"])
