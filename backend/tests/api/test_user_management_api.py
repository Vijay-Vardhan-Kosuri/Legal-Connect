import pytest

@pytest.mark.django_db
def test_admin_suspend_and_activate_user(auth_client, role_users):
    c = auth_client(role_users["admin"])
    uid = role_users["client2"].id
    assert c.post(f"/api/v1/auth/users/{uid}/suspend/", {"reason": "Policy check"}).data["is_suspended"] is True
    assert c.post(f"/api/v1/auth/users/{uid}/activate/").data["is_suspended"] is False
