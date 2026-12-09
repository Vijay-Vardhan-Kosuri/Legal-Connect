import pytest
from apps.reviews.models import Review

@pytest.mark.django_db
def test_lawyer_cannot_moderate_own_review(auth_client, role_users, sample_appointment, sample_clients, sample_lawyers):
    rev = Review.objects.create(appointment=sample_appointment, client=sample_clients["client1"], lawyer=sample_lawyers["lawyer1"], rating=2, comment="Okay")
    res = auth_client(role_users["lawyer1"]).post(f"/api/v1/reviews/{rev.id}/moderate/", {"is_approved": False})
    assert res.status_code == 403
