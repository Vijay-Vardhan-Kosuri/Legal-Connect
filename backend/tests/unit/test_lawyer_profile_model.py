import pytest

@pytest.mark.django_db
def test_lawyer_profile_str(sample_lawyers):
    l1 = sample_lawyers["lawyer1"]
    assert "BAR-TEST-001" in str(l1)
    assert l1.consultation_fee == 2000
