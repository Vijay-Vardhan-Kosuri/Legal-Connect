import pytest
from rest_framework.test import APIClient

@pytest.mark.django_db
def test_forgot_and_reset_password(role_users):
    c = APIClient()
    res = c.post("/api/v1/auth/forgot-password/", {"email": role_users["client1"].email}, format="json")
    assert res.status_code == 200
    token = res.data["reset_token_preview"]
    reset = c.post("/api/v1/auth/reset-password/", {"token": token, "new_password": "NewStrongPassword@99"}, format="json")
    assert reset.status_code == 200
