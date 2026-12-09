import pytest

@pytest.mark.django_db
def test_conversation_unread_and_mark_read(auth_client, role_users):
    c1 = auth_client(role_users["client1"])
    conv = c1.post("/api/v1/messaging/conversations/", {"subject": "Update", "participants": [role_users["lawyer1"].id]}, format="json").data
    c1.post(f"/api/v1/messaging/conversations/{conv['id']}/messages/", {"body": "Ping"}, format="json")
    c2 = auth_client(role_users["lawyer1"])
    assert c2.post(f"/api/v1/messaging/conversations/{conv['id']}/mark-read/").data["marked_read"] == 1
