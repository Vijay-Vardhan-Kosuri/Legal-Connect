import pytest

@pytest.mark.django_db
def test_client_cannot_modify_rbac_permissions(auth_client, role_users, seeded_roles):
    role_id = seeded_roles["CLIENT"].id
    res = auth_client(role_users["client1"]).put(f"/api/v1/rbac/roles/{role_id}/permissions/", {"permission_codenames": ["users.manage"]}, format="json")
    assert res.status_code == 403
