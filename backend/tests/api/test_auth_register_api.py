import pytest
from rest_framework.test import APIClient

@pytest.mark.django_db
def test_register_duplicate_email_fails(seeded_roles):
    c = APIClient()
    payload = {"email": "dup@test.in", "password": "Password@123", "first_name": "A", "last_name": "B", "role": "CLIENT"}
    assert c.post("/api/v1/auth/register/", payload, format="json").status_code == 201
    assert c.post("/api/v1/auth/register/", payload, format="json").status_code == 400
