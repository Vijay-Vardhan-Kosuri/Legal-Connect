import pytest
from datetime import date, timedelta

@pytest.mark.django_db
def test_reschedule_appointment_api(auth_client, role_users, sample_appointment):
    new_date = (date.today() + timedelta(days=10)).isoformat()
    res = auth_client(role_users["client1"]).post(
        f"/api/v1/appointments/{sample_appointment.id}/reschedule/",
        {"scheduled_date": new_date, "start_time": "14:00:00", "end_time": "14:30:00"},
        format="json",
    )
    assert res.status_code == 200
    assert res.data["status"] == "RESCHEDULED"
