import pytest

@pytest.mark.django_db
def test_client_creates_and_admin_resolves_ticket(auth_client, role_users):
    t = auth_client(role_users["client1"]).post("/api/v1/clients/support-tickets/", {"subject": "Billing", "description": "Need receipt"}, format="json")
    assert t.status_code == 201
    upd = auth_client(role_users["admin"]).patch(f"/api/v1/clients/support-tickets/{t.data['id']}/", {"status": "RESOLVED"}, format="json")
    assert upd.data["status"] == "RESOLVED"
