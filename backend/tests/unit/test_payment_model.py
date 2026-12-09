import pytest
from apps.payments.models import Payment, PaymentStatus

@pytest.mark.django_db
def test_payment_transaction_ref_generated(sample_clients, sample_lawyers):
    p = Payment.objects.create(client=sample_clients["client1"], lawyer=sample_lawyers["lawyer1"], amount=2000)
    assert p.transaction_ref.startswith("TXN-")
    assert p.status == PaymentStatus.PENDING
