import pytest
from apps.payments.models import Payment

@pytest.mark.django_db
def test_client2_cannot_view_client1_payment(auth_client, role_users, sample_clients):
    p = Payment.objects.create(client=sample_clients["client1"], amount=1500)
    res = auth_client(role_users["client2"]).get(f"/api/v1/payments/{p.id}/")
    assert res.status_code in (403, 404)
