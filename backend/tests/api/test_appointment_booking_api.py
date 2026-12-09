import pytest
from datetime import date, timedelta

@pytest.mark.django_db
def test_book_appointment_api(auth_client, role_users, sample_lawyers, sample_clients):
    res = auth_client(role_users["client1"]).post(
        "/api/v1/appointments/",
        {
            "lawyer": sample_lawyers["lawyer1"].id,
            "scheduled_date": (date.today() + timedelta(days=4)).isoformat(),
            "start_time": "12:00:00",
            "end_time": "12:30:00",
            "reason": "Contract",
        },
        format="json",
    )
    assert res.status_code == 201
    assert res.data["status"] == "PENDING"
