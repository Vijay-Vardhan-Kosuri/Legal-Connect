"""Integration tests for authentication, appointment booking, conflict detection, and Razorpay payment."""
import pytest
from datetime import date, timedelta


@pytest.mark.django_db
def test_register_and_login_jwt_flow(api_client=None):
    from rest_framework.test import APIClient

    client = APIClient()
    reg = client.post(
        "/api/v1/auth/register/",
        {
            "email": "newclient@legalconnect.in",
            "password": "StrongPassword@2026",
            "first_name": "Aarav",
            "last_name": "Singh",
            "role": "CLIENT",
            "city": "Bengaluru",
        },
        format="json",
    )
    assert reg.status_code == 201
    assert "access" in reg.data

    login = client.post(
        "/api/v1/auth/login/",
        {"email": "newclient@legalconnect.in", "password": "StrongPassword@2026"},
        format="json",
    )
    assert login.status_code == 200
    assert login.data["user"]["role_name"] == "CLIENT"


@pytest.mark.django_db
def test_appointment_booking_and_conflict_prevention(auth_client, role_users, sample_lawyers, sample_clients):
    client = auth_client(role_users["client1"])
    target_date = (date.today() + timedelta(days=5)).isoformat()

    res1 = client.post(
        "/api/v1/appointments/",
        {
            "lawyer": sample_lawyers["lawyer1"].id,
            "scheduled_date": target_date,
            "start_time": "10:00:00",
            "end_time": "10:30:00",
            "consultation_type": "ONLINE",
            "reason": "IP Consultation",
        },
        format="json",
    )
    assert res1.status_code == 201

    # Overlapping slot must be rejected
    res2 = client.post(
        "/api/v1/appointments/",
        {
            "lawyer": sample_lawyers["lawyer1"].id,
            "scheduled_date": target_date,
            "start_time": "10:15:00",
            "end_time": "10:45:00",
            "consultation_type": "ONLINE",
            "reason": "Conflicting Consultation",
        },
        format="json",
    )
    assert res2.status_code == 400


@pytest.mark.django_db
def test_payment_initiation_and_invoice_generation(auth_client, role_users, sample_appointment):
    client = auth_client(role_users["client1"])
    init_res = client.post(
        "/api/v1/payments/initiate/",
        {"appointment": sample_appointment.id},
        format="json",
    )
    assert init_res.status_code == 201
    payment_id = init_res.data["payment"]["id"]

    verify_res = client.post(
        f"/api/v1/payments/{payment_id}/verify/",
        {"simulate_test_success": True},
        format="json",
    )
    assert verify_res.status_code == 200
    assert verify_res.data["payment"]["status"] == "SUCCESS"
    assert verify_res.data["invoice_number"].startswith("INV-")
