import pytest
from datetime import date, timedelta

@pytest.mark.django_db
def test_schedule_hearing_api(auth_client, role_users, sample_case):
    res = auth_client(role_users["lawyer1"]).post(
        "/api/v1/hearings/",
        {"case": sample_case.id, "title": "Arguments", "hearing_date": (date.today() + timedelta(days=6)).isoformat(), "hearing_time": "10:30:00", "court_name": "Delhi HC"},
        format="json",
    )
    assert res.status_code == 201
