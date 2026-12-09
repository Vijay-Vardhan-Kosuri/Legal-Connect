import pytest

@pytest.mark.django_db
def test_receptionist_can_view_appointments_but_not_analytics_admin(auth_client, role_users, sample_appointment):
    c = auth_client(role_users["receptionist"])
    assert c.get("/api/v1/appointments/").status_code == 200
    assert c.get("/api/v1/analytics/admin/").status_code == 403
