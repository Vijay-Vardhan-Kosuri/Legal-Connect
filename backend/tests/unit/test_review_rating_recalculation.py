import pytest
from apps.reviews.models import Review

@pytest.mark.django_db
def test_review_updates_lawyer_average_rating(sample_appointment, sample_clients, sample_lawyers):
    Review.objects.create(appointment=sample_appointment, client=sample_clients["client1"], lawyer=sample_lawyers["lawyer1"], rating=5, comment="Great")
    sample_lawyers["lawyer1"].refresh_from_db()
    assert float(sample_lawyers["lawyer1"].average_rating) == 5.0
    assert sample_lawyers["lawyer1"].total_reviews == 1
