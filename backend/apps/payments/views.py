"""Views for payment initiation, verification, history, and refunds."""
from django.db import transaction
from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from apps.appointments.models import Appointment
from apps.audit.services import log_audit_event
from apps.clients.models import ClientProfile
from apps.invoicing.services import create_invoice_for_payment
from apps.permissions.models import RoleChoices
from apps.permissions.permissions import (
    IsActiveVerifiedUser,
    IsFinanceOrAdmin,
    get_user_role_name,
)
from .models import Payment, PaymentStatus, Refund
from .serializers import PaymentSerializer, RefundSerializer
from .services import create_razorpay_test_order, verify_razorpay_signature


class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.select_related("client__user", "lawyer__user", "appointment").all()
    serializer_class = PaymentSerializer
    permission_classes = [IsActiveVerifiedUser]
    filterset_fields = ["status", "gateway", "client", "lawyer"]
    search_fields = ["transaction_ref", "gateway_order_id", "client__user__email"]

    def get_queryset(self):
        qs = super().get_queryset()
        role_name = get_user_role_name(self.request.user)
        if role_name in (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN, RoleChoices.FINANCE_MANAGER):
            return qs
        if role_name == RoleChoices.CLIENT:
            return qs.filter(client__user=self.request.user)
        if role_name == RoleChoices.LAWYER:
            return qs.filter(lawyer__user=self.request.user)
        return qs.none()

    @action(detail=False, methods=["post"], url_path="initiate")
    @transaction.atomic
    def initiate(self, request):
        appointment_id = request.data.get("appointment")
        appointment = None
        lawyer = None
        amount = request.data.get("amount")

        if appointment_id:
            appointment = Appointment.objects.select_related("lawyer", "client").filter(id=appointment_id).first()
            if not appointment:
                return Response({"detail": "Appointment not found."}, status=status.HTTP_404_NOT_FOUND)
            amount = appointment.fee_amount
            lawyer = appointment.lawyer
            client = appointment.client
        else:
            client, _ = ClientProfile.objects.get_or_create(user=request.user)

        if not amount or float(amount) <= 0:
            return Response({"detail": "Valid positive amount is required."}, status=status.HTTP_400_BAD_REQUEST)

        payment = Payment.objects.create(
            appointment=appointment,
            client=client,
            lawyer=lawyer,
            amount=amount,
            currency="INR",
            status=PaymentStatus.PENDING,
        )
        order = create_razorpay_test_order(float(amount), payment.transaction_ref)
        payment.gateway_order_id = order["id"]
        payment.save(update_fields=["gateway_order_id"])

        return Response(
            {"payment": PaymentSerializer(payment).data, "razorpay_order": order},
            status=status.HTTP_201_CREATED,
        )

    @action(detail=True, methods=["post"], url_path="verify")
    @transaction.atomic
    def verify(self, request, pk=None):
        payment = self.get_object()
        order_id = request.data.get("razorpay_order_id", payment.gateway_order_id)
        payment_id = request.data.get("razorpay_payment_id", f"pay_test_{payment.id}")
        signature = request.data.get("razorpay_signature", "")
        simulate = request.data.get("simulate_test_success", False)

        is_valid = bool(simulate) or verify_razorpay_signature(order_id, payment_id, signature)
        if not is_valid:
            payment.status = PaymentStatus.FAILED
            payment.save(update_fields=["status", "updated_at"])
            return Response({"detail": "Payment signature verification failed."}, status=status.HTTP_400_BAD_REQUEST)

        payment.gateway_payment_id = payment_id
        payment.gateway_signature = signature or "simulated_test_signature"
        payment.status = PaymentStatus.SUCCESS
        payment.paid_at = timezone.now()
        payment.save()

        if payment.appointment:
            payment.appointment.is_paid = True
            payment.appointment.save(update_fields=["is_paid"])

        invoice = create_invoice_for_payment(payment)
        log_audit_event(
            actor=request.user,
            action="PAYMENT_VERIFIED",
            resource_type="Payment",
            resource_id=payment.transaction_ref,
            request=request,
        )
        return Response(
            {"payment": PaymentSerializer(payment).data, "invoice_number": invoice.invoice_number}
        )


class RefundViewSet(viewsets.ModelViewSet):
    queryset = Refund.objects.select_related("payment", "requested_by", "processed_by").all()
    serializer_class = RefundSerializer
    permission_classes = [IsActiveVerifiedUser]
    filterset_fields = ["status"]

    def get_queryset(self):
        qs = super().get_queryset()
        role_name = get_user_role_name(self.request.user)
        if role_name in (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN, RoleChoices.FINANCE_MANAGER):
            return qs
        return qs.filter(requested_by=self.request.user)

    def perform_create(self, serializer):
        serializer.save(requested_by=self.request.user)

    @action(detail=True, methods=["post"], permission_classes=[IsFinanceOrAdmin], url_path="process")
    @transaction.atomic
    def process(self, request, pk=None):
        refund = self.get_object()
        decision = request.data.get("status", Refund.RefundStatus.PROCESSED)
        if decision not in (Refund.RefundStatus.APPROVED, Refund.RefundStatus.PROCESSED, Refund.RefundStatus.REJECTED):
            return Response({"detail": "Invalid refund decision."}, status=status.HTTP_400_BAD_REQUEST)
        refund.status = decision
        refund.processed_by = request.user
        refund.processed_at = timezone.now()
        refund.save()
        if decision == Refund.RefundStatus.PROCESSED:
            refund.payment.status = PaymentStatus.REFUNDED
            refund.payment.save(update_fields=["status"])
        return Response(RefundSerializer(refund).data)
