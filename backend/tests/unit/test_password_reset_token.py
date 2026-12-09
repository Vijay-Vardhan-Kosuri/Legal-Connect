import pytest
from apps.accounts.models import PasswordResetToken

@pytest.mark.django_db
def test_password_reset_token_creation(role_users):
    tok = PasswordResetToken.objects.create(user=role_users["lawyer1"])
    assert tok.is_valid is True
    assert tok.token is not None
