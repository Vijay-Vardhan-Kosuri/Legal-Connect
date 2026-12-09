import pytest

@pytest.mark.django_db
def test_other_client_cannot_access_appointment(auth_client, role_users, sample_appointment):
    res = auth_client(role_users["client2"]).get(f"/api/v1/appointments/{sample_appointment.id}/")
    assert res.status_code in (403, 404)
