import pytest

@pytest.mark.django_db
def test_create_conversation_and_send_message(auth_client, role_users):
    c = auth_client(role_users["client1"])
    conv = c.post("/api/v1/messaging/conversations/", {"subject": "Question", "participants": [role_users["lawyer1"].id]}, format="json")
    assert conv.status_code == 201
    msg = c.post(f"/api/v1/messaging/conversations/{conv.data['id']}/messages/", {"body": "Hello Advocate"}, format="json")
    assert msg.status_code == 201
