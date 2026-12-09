"""Serializers for Payment and Refund."""
from rest_framework import serializers
from .models import Payment, Refund


class PaymentSerializer(serializers.ModelSerializer):
    client_name = serializers.CharField(source="client.user.full_name", read_only=True)
    lawyer_name = serializers.CharField(source="lawyer.user.full_name", read_only=True, default=None)
    appointment_number = serializers.CharField(
        source="appointment.appointment_number", read_only=True, default=None
    )

    class Meta:
        model = Payment
        fields = [
            "id",
            "transaction_ref",
            "appointment",
            "appointment_number",
            "case",
            "client",
            "client_name",
            "lawyer",
            "lawyer_name",
            "amount",
            "currency",
            "gateway",
            "gateway_order_id",
            "gateway_payment_id",
            "status",
            "paid_at",
            "created_at",
        ]
        read_only_fields = [
            "transaction_ref",
            "gateway_order_id",
            "gateway_payment_id",
            "status",
            "paid_at",
            "created_at",
        ]


class RefundSerializer(serializers.ModelSerializer):
    payment_ref = serializers.CharField(source="payment.transaction_ref", read_only=True)

    class Meta:
        model = Refund
        fields = [
            "id",
            "refund_ref",
            "payment",
            "payment_ref",
            "amount",
            "reason",
            "status",
            "requested_by",
            "processed_by",
            "processed_at",
            "created_at",
        ]
        read_only_fields = ["refund_ref", "status", "requested_by", "processed_by", "processed_at", "created_at"]
