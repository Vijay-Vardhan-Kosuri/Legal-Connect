"""Comprehensive RBAC boundary tests across all 7 LegalConnect roles."""
import pytest
from django.urls import reverse
from apps.permissions.models import RoleChoices


@pytest.mark.django_db
def test_all_seven_roles_seeded(seeded_roles):
    expected = {
        RoleChoices.SUPER_ADMIN,
        RoleChoices.ADMIN,
        RoleChoices.LAWYER,
        RoleChoices.CLIENT,
        RoleChoices.LEGAL_ASSISTANT,
        RoleChoices.RECEPTIONIST,
        RoleChoices.FINANCE_MANAGER,
    }
    assert set(seeded_roles.keys()) == expected


@pytest.mark.django_db
def test_client_cannot_access_admin_users_endpoint(auth_client, role_users):
    client = auth_client(role_users["client1"])
    res = client.get("/api/v1/auth/users/")
    assert res.status_code == 403


@pytest.mark.django_db
def test_receptionist_cannot_access_confidential_cases(auth_client, role_users, sample_case):
    client = auth_client(role_users["receptionist"])
    list_res = client.get("/api/v1/cases/")
    assert list_res.status_code == 200
    assert list_res.data["count"] == 0
    detail_res = client.get(f"/api/v1/cases/{sample_case.id}/")
    assert detail_res.status_code in (403, 404)


@pytest.mark.django_db
def test_finance_manager_cannot_access_confidential_cases(auth_client, role_users, sample_case):
    client = auth_client(role_users["finance"])
    list_res = client.get("/api/v1/cases/")
    assert list_res.status_code == 200
    assert list_res.data["count"] == 0
    detail_res = client.get(f"/api/v1/cases/{sample_case.id}/")
    assert detail_res.status_code in (403, 404)


@pytest.mark.django_db
def test_unrelated_lawyer_cannot_access_other_lawyer_case(auth_client, role_users, sample_case):
    client = auth_client(role_users["lawyer2"])
    res = client.get(f"/api/v1/cases/{sample_case.id}/")
    assert res.status_code in (403, 404)


@pytest.mark.django_db
def test_assigned_paralegal_can_access_assigned_case(auth_client, role_users, sample_case):
    client = auth_client(role_users["paralegal"])
    res = client.get(f"/api/v1/cases/{sample_case.id}/")
    assert res.status_code == 200
    assert res.data["case_number"] == sample_case.case_number


@pytest.mark.django_db
def test_suspended_user_is_blocked(auth_client, role_users):
    user = role_users["client1"]
    user.is_suspended = True
    user.save()
    client = auth_client(user)
    res = client.get("/api/v1/auth/me/")
    assert res.status_code == 403


@pytest.mark.django_db
def test_super_admin_can_access_rbac_and_audit(auth_client, role_users):
    client = auth_client(role_users["super_admin"])
    assert client.get("/api/v1/rbac/roles/").status_code == 200
    assert client.get("/api/v1/audit/logs/").status_code == 200
    assert client.get("/api/v1/analytics/admin/").status_code == 200
