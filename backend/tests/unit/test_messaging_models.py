import pytest
from apps.messaging.models import Conversation, Message

@pytest.mark.django_db
def test_conversation_and_message(role_users, sample_case):
    conv = Conversation.objects.create(subject="Case Strategy", case=sample_case)
    conv.participants.add(role_users["client1"], role_users["lawyer1"])
    msg = Message.objects.create(conversation=conv, sender=role_users["lawyer1"], body="Hello client")
    assert msg.is_read is False
    assert conv.messages.count() == 1
