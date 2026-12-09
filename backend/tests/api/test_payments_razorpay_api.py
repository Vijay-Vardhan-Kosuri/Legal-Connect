import pytest

@pytest.mark.django_db
def test_payment_list_for_client(auth_client, role_users, sample_appointment):
    c = auth_client(role_users["client1"])
    c.post("/api/v1/payments/initiate/", {"appointment": sample_appointment.id}, format="json")
    res = c.get("/api/v1/payments/")
    assert res.status_code == 200
    assert res.data["count"] == 1
