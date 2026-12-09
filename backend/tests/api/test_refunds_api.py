import pytest
from apps.payments.models import Payment, PaymentStatus

@pytest.mark.django_db
def test_finance_processes_refund(auth_client, role_users, sample_clients):
    p = Payment.objects.create(client=sample_clients["client1"], amount=1000, status=PaymentStatus.SUCCESS)
    c_client = auth_client(role_users["client1"])
    r = c_client.post("/api/v1/payments/refunds/", {"payment": p.id, "amount": 1000, "reason": "Reschedule failed"}, format="json")
    assert r.status_code == 201
    proc = auth_client(role_users["finance"]).post(f"/api/v1/payments/refunds/{r.data['id']}/process/", {"status": "PROCESSED"}, format="json")
    assert proc.status_code == 200
    assert proc.data["status"] == "PROCESSED"
