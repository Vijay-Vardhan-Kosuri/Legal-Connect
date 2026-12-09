import pytest

@pytest.mark.django_db
def test_client_cannot_confirm_own_appointment(auth_client, role_users, sample_appointment):
    res = auth_client(role_users["client1"]).post(f"/api/v1/appointments/{sample_appointment.id}/confirm/")
    assert res.status_code == 403
