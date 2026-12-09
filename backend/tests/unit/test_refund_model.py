import pytest
from apps.payments.models import Payment, Refund

@pytest.mark.django_db
def test_refund_ref_generation(sample_clients, role_users):
    p = Payment.objects.create(client=sample_clients["client1"], amount=1000)
    r = Refund.objects.create(payment=p, amount=1000, reason="Cancelled", requested_by=role_users["client1"])
    assert r.refund_ref.startswith("RFD-")
