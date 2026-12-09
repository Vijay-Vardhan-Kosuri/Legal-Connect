import pytest
from apps.clients.models import SupportTicket

@pytest.mark.django_db
def test_support_ticket_defaults(role_users):
    t = SupportTicket.objects.create(user=role_users["client1"], subject="Help", description="Need invoice copy")
    assert t.status == SupportTicket.TicketStatus.OPEN
    assert t.priority == "MEDIUM"
