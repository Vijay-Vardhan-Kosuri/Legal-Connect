"""Serializers for Invoice."""
from rest_framework import serializers
from .models import Invoice


class InvoiceSerializer(serializers.ModelSerializer):
    client_name = serializers.CharField(source="client.user.full_name", read_only=True)
    lawyer_name = serializers.CharField(source="lawyer.user.full_name", read_only=True, default=None)

    class Meta:
        model = Invoice
        fields = [
            "id",
            "invoice_number",
            "payment",
            "client",
            "client_name",
            "lawyer",
            "lawyer_name",
            "case",
            "title",
            "subtotal",
            "tax_rate",
            "tax_amount",
            "total_amount",
            "status",
            "due_date",
            "issued_at",
            "paid_at",
            "notes",
        ]
        read_only_fields = ["invoice_number", "tax_amount", "total_amount", "issued_at", "paid_at"]
