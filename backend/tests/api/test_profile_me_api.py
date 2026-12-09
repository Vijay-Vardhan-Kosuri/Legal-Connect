import pytest

@pytest.mark.django_db
def test_me_retrieve_and_update(auth_client, role_users):
    c = auth_client(role_users["client1"])
    assert c.get("/api/v1/auth/me/").status_code == 200
    patch = c.patch("/api/v1/auth/me/", {"first_name": "UpdatedName", "city": "Pune"}, format="json")
    assert patch.status_code == 200
    assert patch.data["first_name"] == "UpdatedName"
