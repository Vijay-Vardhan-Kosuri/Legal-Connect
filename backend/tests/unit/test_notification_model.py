import pytest
from apps.notifications.models import Notification, NotificationType
from apps.notifications.tasks import create_notification

@pytest.mark.django_db
def test_create_notification_helper(role_users):
    n = create_notification(recipient=role_users["client1"], title="Hearing Tomorrow", message="10 AM", notification_type=NotificationType.HEARING)
    assert n.is_read is False
    assert Notification.objects.count() == 1
