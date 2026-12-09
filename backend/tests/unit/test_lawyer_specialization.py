import pytest
from apps.lawyers.models import LawyerSpecialization

@pytest.mark.django_db
def test_lawyer_specialization_slug(sample_lawyers):
    spec = LawyerSpecialization.objects.get(slug="corporate-law")
    assert spec.lawyers.count() == 1
