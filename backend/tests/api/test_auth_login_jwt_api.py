import pytest
from rest_framework.test import APIClient

@pytest.mark.django_db
def test_login_invalid_password_returns_400(role_users):
    res = APIClient().post("/api/v1/auth/login/", {"email": role_users["client1"].email, "password": "wrong"}, format="json")
    assert res.status_code == 400
