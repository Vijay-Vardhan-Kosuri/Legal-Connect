import pytest

@pytest.mark.django_db
def test_logout_endpoint_succeeds(auth_client, role_users):
    res = auth_client(role_users["client1"]).post("/api/v1/auth/logout/", {}, format="json")
    assert res.status_code == 200
