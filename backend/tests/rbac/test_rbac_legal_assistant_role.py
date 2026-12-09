import pytest

@pytest.mark.django_db
def test_paralegal_cannot_create_new_case(auth_client, role_users, sample_clients):
    res = auth_client(role_users["paralegal"]).post("/api/v1/cases/", {"title": "Unauthorized", "description": "x", "client": sample_clients["client1"].id})
    assert res.status_code == 403
