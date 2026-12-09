import pytest
from apps.cases.models import CaseCategory

@pytest.mark.django_db
def test_case_category_str(sample_case):
    cat = CaseCategory.objects.get(slug="corporate-law")
    assert str(cat) == "Corporate Law"
