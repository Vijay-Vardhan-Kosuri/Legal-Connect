import pytest

@pytest.mark.django_db
def test_admin_cannot_write_system_settings(auth_client, role_users):
    res = auth_client(role_users["admin"]).post("/api/v1/audit/settings/", {"key": "x", "value": {}}, format="json")
    assert res.status_code == 403
