import pytest
from apps.permissions.models import Permission

@pytest.mark.django_db
def test_permission_catalog_populated(seeded_roles):
    assert Permission.objects.count() >= 30
    assert Permission.objects.filter(module="cases").exists()
