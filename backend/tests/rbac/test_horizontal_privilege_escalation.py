import pytest

@pytest.mark.django_db
def test_lawyer2_cannot_view_lawyer1_cases(auth_client, role_users, sample_case):
    res = auth_client(role_users["lawyer2"]).get("/api/v1/cases/")
    assert res.status_code == 200
    assert res.data["count"] == 0
