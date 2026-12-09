import pytest

@pytest.mark.django_db
def test_admin_analytics_reflects_db_counts(auth_client, role_users, sample_case, sample_appointment):
    res = auth_client(role_users["admin"]).get("/api/v1/analytics/admin/")
    assert res.status_code == 200
    assert res.data["active_cases"] >= 1
    assert res.data["total_appointments"] >= 1
