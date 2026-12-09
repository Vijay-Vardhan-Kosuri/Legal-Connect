import pytest
from apps.appointments.models import AppointmentStatus

@pytest.mark.django_db
def test_client_reviews_completed_appointment(auth_client, role_users, sample_appointment):
    sample_appointment.status = AppointmentStatus.COMPLETED
    sample_appointment.save()
    res = auth_client(role_users["client1"]).post(
        "/api/v1/reviews/",
        {"appointment": sample_appointment.id, "rating": 5, "title": "Excellent", "comment": "Very helpful"},
        format="json",
    )
    assert res.status_code == 201
