import pytest

@pytest.mark.django_db
def test_super_admin_can_seed_roles(auth_client, role_users):
    res = auth_client(role_users["super_admin"]).post("/api/v1/rbac/roles/seed/")
    assert res.status_code == 200
