import pytest

@pytest.mark.django_db
def test_lawyer_confirms_and_completes_appointment(auth_client, role_users, sample_appointment):
    c = auth_client(role_users["lawyer1"])
    assert c.post(f"/api/v1/appointments/{sample_appointment.id}/confirm/").data["status"] == "CONFIRMED"
    assert c.post(f"/api/v1/appointments/{sample_appointment.id}/complete/").data["status"] == "COMPLETED"
