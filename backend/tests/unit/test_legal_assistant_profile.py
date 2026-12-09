import pytest
from apps.clients.models import LegalAssistantProfile

@pytest.mark.django_db
def test_legal_assistant_supervision(role_users, sample_lawyers):
    la = LegalAssistantProfile.objects.create(user=role_users["paralegal"], supervising_lawyer=sample_lawyers["lawyer1"])
    assert la.supervising_lawyer == sample_lawyers["lawyer1"]
