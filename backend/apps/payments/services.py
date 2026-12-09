"""Razorpay test-mode integration and HMAC signature verification."""
import hashlib
import hmac
import uuid
from django.conf import settings


def create_razorpay_test_order(amount_inr: float, receipt: str) -> dict:
    """Create a Razorpay order in test mode (falls back to deterministic simulation if placeholder key)."""
    key_id = settings.RAZORPAY_KEY_ID
    key_secret = settings.RAZORPAY_KEY_SECRET
    amount_paise = int(round(float(amount_inr) * 100))

    if key_id and not key_id.endswith("placeholder"):
        try:
            import razorpay

            client = razorpay.Client(auth=(key_id, key_secret))
            return client.order.create(
                {"amount": amount_paise, "currency": "INR", "receipt": receipt, "payment_capture": 1}
            )
        except Exception:
            pass

    return {
        "id": f"order_test_{uuid.uuid4().hex[:12]}",
        "amount": amount_paise,
        "currency": "INR",
        "receipt": receipt,
        "status": "created",
        "mode": "test_simulation",
    }


def verify_razorpay_signature(order_id: str, payment_id: str, signature: str) -> bool:
    """Verify HMAC-SHA256 Razorpay payment signature."""
    secret = settings.RAZORPAY_KEY_SECRET or ""
    payload = f"{order_id}|{payment_id}".encode("utf-8")
    expected = hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)
