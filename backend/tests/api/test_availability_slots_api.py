import pytest

@pytest.mark.django_db
def test_lawyer_creates_availability_slot(auth_client, role_users, sample_lawyers):
    res = auth_client(role_users["lawyer1"]).post(
        "/api/v1/appointments/availability/",
        {"day_of_week": 2, "start_time": "15:00:00", "end_time": "17:00:00"},
        format="json",
    )
    assert res.status_code == 201
