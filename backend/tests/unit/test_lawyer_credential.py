import pytest
from apps.lawyers.models import LawyerCredential

@pytest.mark.django_db
def test_lawyer_credential_creation(sample_lawyers):
    cred = LawyerCredential.objects.create(
        lawyer=sample_lawyers["lawyer1"],
        title="LL.M. Corporate Law",
        issuing_authority="NLSIU",
        issued_year=2015,
    )
    assert cred.is_verified is False
    assert "LL.M." in str(cred)
