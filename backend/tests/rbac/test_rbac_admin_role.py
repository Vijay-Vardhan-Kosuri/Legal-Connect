import pytest

@pytest.mark.django_db
def test_admin_can_list_users_and_audit(auth_client, role_users):
    c = auth_client(role_users["admin"])
    assert c.get("/api/v1/auth/users/").status_code == 200
    assert c.get("/api/v1/audit/logs/").status_code == 200
