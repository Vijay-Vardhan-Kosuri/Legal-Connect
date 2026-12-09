import pytest
from datetime import timedelta
from django.utils import timezone
from apps.accounts.models import EmailVerificationToken

@pytest.mark.django_db
def test_email_token_validity_and_expiry(role_users):
    tok = EmailVerificationToken.objects.create(user=role_users["client1"])
    assert tok.is_valid is True
    tok.is_used = True
    tok.save()
    assert tok.is_valid is False
    tok2 = EmailVerificationToken.objects.create(user=role_users["client1"], expires_at=timezone.now() - timedelta(hours=1))
    assert tok2.is_valid is False
