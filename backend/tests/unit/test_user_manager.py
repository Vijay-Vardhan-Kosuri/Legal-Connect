import pytest
from apps.accounts.models import User

@pytest.mark.django_db
def test_create_user_normalizes_email_and_sets_username():
    u = User.objects.create_user(email="UPPER@Example.COM", password="Password@123", first_name="A", last_name="B")
    assert u.email == "upper@example.com"
    assert u.username.startswith("upper_")
    assert u.check_password("Password@123")
