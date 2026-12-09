import pytest
from apps.permissions.models import RoleChoices

@pytest.mark.django_db
def test_super_admin_has_all_permissions(seeded_roles):
    sa = seeded_roles[RoleChoices.SUPER_ADMIN]
    assert sa.has_permission("anything.arbitrary") is True
