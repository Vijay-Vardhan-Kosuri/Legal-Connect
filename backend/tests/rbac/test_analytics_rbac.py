import pytest

@pytest.mark.django_db
def test_client_cannot_access_lawyer_or_finance_analytics(auth_client, role_users):
    c = auth_client(role_users["client1"])
    assert c.get("/api/v1/analytics/lawyer/").status_code == 403
    assert c.get("/api/v1/analytics/finance/").status_code == 403
