import pytest
from apps.notifications.tasks import create_notification

@pytest.mark.django_db
def test_mark_notifications_read(auth_client, role_users):
    n = create_notification(recipient=role_users["client1"], title="Test", message="Body")
    c = auth_client(role_users["client1"])
    assert c.post(f"/api/v1/notifications/{n.id}/read/").data["is_read"] is True
    assert c.post("/api/v1/notifications/read-all/").status_code == 200
