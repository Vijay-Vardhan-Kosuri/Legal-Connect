import pytest
from rest_framework.test import APIClient
from apps.accounts.models import EmailVerificationToken

@pytest.mark.django_db
def test_verify_email_token_endpoint(role_users):
    u = role_users["client1"]
    u.is_verified = False
    u.save()
    tok = EmailVerificationToken.objects.create(user=u)
    res = APIClient().post("/api/v1/auth/verify-email/", {"token": str(tok.token)}, format="json")
    assert res.status_code == 200
    u.refresh_from_db()
    assert u.is_verified is True
