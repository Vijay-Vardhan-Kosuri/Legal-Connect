import pytest

@pytest.mark.django_db
def test_lawyer_cannot_verify_other_lawyers(auth_client, role_users, sample_lawyers):
    res = auth_client(role_users["lawyer1"]).post(f"/api/v1/lawyers/{sample_lawyers['lawyer2'].id}/verify/", {"status": "APPROVED"})
    assert res.status_code == 403
