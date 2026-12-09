import pytest

@pytest.mark.django_db
def test_lawyer_verification_end_to_end(auth_client, role_users, sample_lawyers):
    l2 = sample_lawyers["lawyer2"]
    auth_client(role_users["lawyer2"]).post("/api/v1/lawyers/credentials/", {"title": "Bar Cert", "issuing_authority": "BCI"}, format="json")
    auth_client(role_users["admin"]).post(f"/api/v1/lawyers/{l2.id}/verify/", {"status": "APPROVED"}, format="json")
    l2.refresh_from_db()
    assert l2.verification_status == "APPROVED"
