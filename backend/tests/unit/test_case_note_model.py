import pytest
from apps.cases.models import CaseNote

@pytest.mark.django_db
def test_case_note_creation(sample_case, role_users):
    note = CaseNote.objects.create(case=sample_case, author=role_users["lawyer1"], title="Drafting", content="Reviewed evidence")
    assert note.is_internal is False
