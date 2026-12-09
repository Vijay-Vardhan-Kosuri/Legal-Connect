import pytest
from decimal import Decimal
from apps.invoicing.models import Invoice

@pytest.mark.django_db
def test_client2_cannot_view_client1_invoice(auth_client, role_users, sample_clients):
    inv = Invoice.objects.create(client=sample_clients["client1"], subtotal=Decimal("1000.00"))
    res = auth_client(role_users["client2"]).get(f"/api/v1/invoices/{inv.id}/")
    assert res.status_code in (403, 404)
