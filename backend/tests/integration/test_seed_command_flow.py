import pytest
from django.core.management import call_command
from apps.accounts.models import User

@pytest.mark.django_db
def test_seed_legalconnect_command_idempotent():
    call_command("seed_legalconnect")
    call_command("seed_legalconnect")
    assert User.objects.filter(email="superadmin@legalconnect.in").exists()
