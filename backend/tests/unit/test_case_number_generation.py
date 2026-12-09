import pytest

@pytest.mark.django_db
def test_case_number_prefix(sample_case):
    assert sample_case.case_number.startswith("LC-")
    assert sample_case.is_confidential is True
