import pytest
from decimal import Decimal
from apps.invoicing.models import Invoice

@pytest.mark.django_db
def test_invoice_calculates_gst_and_total(sample_clients):
    inv = Invoice.objects.create(client=sample_clients["client1"], subtotal=Decimal("1000.00"), tax_rate=Decimal("18.00"))
    assert inv.invoice_number.startswith("INV-")
    assert inv.tax_amount == Decimal("180.00")
    assert inv.total_amount == Decimal("1180.00")
