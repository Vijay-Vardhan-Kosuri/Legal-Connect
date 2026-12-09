import pytest


@pytest.mark.django_db
def test_user_profile_defaults(role_users):
    prof = role_users["client1"].profile
    assert prof.country == "India"
    assert prof.timezone == "Asia/Kolkata"
