import pytest
from apps.appointments.models import AppointmentStatus

@pytest.mark.django_db
def test_review_moderation_updates_rating(auth_client, role_users, sample_appointment, sample_lawyers):
    sample_appointment.status = AppointmentStatus.COMPLETED
    sample_appointment.save()
    rev = auth_client(role_users["client1"]).post("/api/v1/reviews/", {"appointment": sample_appointment.id, "rating": 5, "comment": "Great"}, format="json")
    auth_client(role_users["admin"]).post(f"/api/v1/reviews/{rev.data['id']}/moderate/", {"is_approved": False}, format="json")
    sample_lawyers["lawyer1"].refresh_from_db()
    assert sample_lawyers["lawyer1"].total_reviews == 0
