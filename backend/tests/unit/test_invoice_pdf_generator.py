import pytest
from decimal import Decimal
from apps.invoicing.models import Invoice
from apps.invoicing.services import generate_invoice_pdf

@pytest.mark.django_db
def test_generate_invoice_pdf_returns_pdf_bytes(sample_clients, sample_lawyers):
    inv = Invoice.objects.create(client=sample_clients["client1"], lawyer=sample_lawyers["lawyer1"], subtotal=Decimal("2000.00"))
    pdf = generate_invoice_pdf(inv)
    assert pdf.startswith(b"%PDF")
