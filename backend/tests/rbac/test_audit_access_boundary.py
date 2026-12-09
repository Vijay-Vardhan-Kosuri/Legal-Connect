import pytest

@pytest.mark.django_db
def test_non_admin_roles_denied_audit_logs(auth_client, role_users):
    for key in ("lawyer1", "client1", "paralegal", "receptionist", "finance"):
        assert auth_client(role_users[key]).get("/api/v1/audit/logs/").status_code == 403
