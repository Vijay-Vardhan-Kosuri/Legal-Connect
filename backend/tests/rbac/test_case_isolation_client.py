import pytest

@pytest.mark.django_db
def test_other_client_cannot_view_another_clients_case(auth_client, role_users, sample_case):
    res = auth_client(role_users["client2"]).get(f"/api/v1/cases/{sample_case.id}/")
    assert res.status_code in (403, 404)
