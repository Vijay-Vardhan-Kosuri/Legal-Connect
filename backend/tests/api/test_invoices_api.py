import pytest
from decimal import Decimal
from apps.invoicing.models import Invoice

@pytest.mark.django_db
def test_download_invoice_pdf_api(auth_client, role_users, sample_clients):
    inv = Invoice.objects.create(client=sample_clients["client1"], subtotal=Decimal("1200.00"))
    res = auth_client(role_users["client1"]).get(f"/api/v1/invoices/{inv.id}/pdf/")
    assert res.status_code == 200
    assert res["Content-Type"] == "application/pdf"
