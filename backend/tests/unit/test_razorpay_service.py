import hashlib
import hmac
from django.conf import settings
from apps.payments.services import create_razorpay_test_order, verify_razorpay_signature

def test_create_razorpay_test_order_simulation():
    order = create_razorpay_test_order(1500.0, "TXN-123")
    assert order["amount"] == 150000
    assert order["currency"] == "INR"

def test_verify_razorpay_signature_hmac():
    order_id = "order_123"
    payment_id = "pay_456"
    payload = f"{order_id}|{payment_id}".encode("utf-8")
    sig = hmac.new(settings.RAZORPAY_KEY_SECRET.encode("utf-8"), payload, hashlib.sha256).hexdigest()
    assert verify_razorpay_signature(order_id, payment_id, sig) is True
    assert verify_razorpay_signature(order_id, payment_id, "tampered") is False
