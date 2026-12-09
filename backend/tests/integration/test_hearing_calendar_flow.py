import pytest
from datetime import date

@pytest.mark.django_db
def test_client_sees_scheduled_hearing(auth_client, role_users, sample_case):
    auth_client(role_users["lawyer1"]).post(
        "/api/v1/hearings/",
        {"case": sample_case.id, "title": "Bail Hearing", "hearing_date": date.today().isoformat(), "hearing_time": "10:00:00", "court_name": "SC"},
        format="json",
    )
    res = auth_client(role_users["client1"]).get("/api/v1/hearings/")
    assert res.data["count"] == 1
