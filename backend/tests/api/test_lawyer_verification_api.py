import pytest

@pytest.mark.django_db
def test_admin_approves_pending_lawyer(auth_client, role_users, sample_lawyers):
    l2 = sample_lawyers["lawyer2"]
    res = auth_client(role_users["admin"]).post(f"/api/v1/lawyers/{l2.id}/verify/", {"status": "APPROVED"}, format="json")
    assert res.status_code == 200
    assert res.data["verification_status"] == "APPROVED"
