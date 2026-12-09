import pytest

@pytest.mark.django_db
def test_finance_manager_can_access_finance_analytics(auth_client, role_users):
    c = auth_client(role_users["finance"])
    assert c.get("/api/v1/analytics/finance/").status_code == 200
    assert c.get("/api/v1/analytics/admin/").status_code == 403
