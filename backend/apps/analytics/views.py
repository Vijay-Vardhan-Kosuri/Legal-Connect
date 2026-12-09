"""Role-scoped analytics endpoints for Admin, Lawyer, Client, and Finance Manager."""
from django.db.models import Count, Sum
from django.utils import timezone
from rest_framework.response import Response
from rest_framework.views import APIView
from apps.accounts.models import User
from apps.appointments.models import Appointment, AppointmentStatus
from apps.cases.models import Case, CaseStatus
from apps.clients.models import ClientProfile
from apps.invoicing.models import Invoice, InvoiceStatus
from apps.lawyers.models import LawyerProfile, VerificationStatus
from apps.payments.models import Payment, PaymentStatus, Refund
from apps.permissions.permissions import (
    IsAdminOrSuperAdmin,
    IsClient,
    IsFinanceOrAdmin,
    IsLawyer,
)


class AdminAnalyticsView(APIView):
    permission_classes = [IsAdminOrSuperAdmin]

    def get(self, request):
        total_revenue = (
            Payment.objects.filter(status=PaymentStatus.SUCCESS).aggregate(total=Sum("amount"))["total"] or 0
        )
        case_by_status = list(Case.objects.values("status").annotate(count=Count("id")).order_by("status"))
        apt_by_status = list(Appointment.objects.values("status").annotate(count=Count("id")).order_by("status"))
        return Response(
            {
                "total_users": User.objects.count(),
                "total_lawyers": LawyerProfile.objects.count(),
                "verified_lawyers": LawyerProfile.objects.filter(
                    verification_status=VerificationStatus.APPROVED
                ).count(),
                "pending_verifications": LawyerProfile.objects.filter(
                    verification_status=VerificationStatus.PENDING
                ).count(),
                "total_clients": ClientProfile.objects.count(),
                "total_appointments": Appointment.objects.count(),
                "active_cases": Case.objects.exclude(
                    status__in=[CaseStatus.CLOSED, CaseStatus.ARCHIVED, CaseStatus.RESOLVED]
                ).count(),
                "completed_cases": Case.objects.filter(
                    status__in=[CaseStatus.RESOLVED, CaseStatus.CLOSED]
                ).count(),
                "platform_revenue": float(total_revenue),
                "cases_by_status": case_by_status,
                "appointments_by_status": apt_by_status,
            }
        )


class LawyerAnalyticsView(APIView):
    permission_classes = [IsLawyer]

    def get(self, request):
        lawyer = LawyerProfile.objects.filter(user=request.user).first()
        if not lawyer:
            return Response({"total_clients": 0, "upcoming_appointments": 0, "active_cases": 0, "earnings": 0})
        today = timezone.localdate()
        earnings = (
            Payment.objects.filter(lawyer=lawyer, status=PaymentStatus.SUCCESS).aggregate(
                total=Sum("amount")
            )["total"]
            or 0
        )
        return Response(
            {
                "total_clients": Appointment.objects.filter(lawyer=lawyer).values("client").distinct().count(),
                "upcoming_appointments": Appointment.objects.filter(
                    lawyer=lawyer,
                    scheduled_date__gte=today,
                    status__in=[AppointmentStatus.PENDING, AppointmentStatus.CONFIRMED],
                ).count(),
                "active_cases": Case.objects.filter(primary_lawyer=lawyer)
                .exclude(status__in=[CaseStatus.CLOSED, CaseStatus.ARCHIVED])
                .count(),
                "completed_cases": Case.objects.filter(
                    primary_lawyer=lawyer, status__in=[CaseStatus.RESOLVED, CaseStatus.CLOSED]
                ).count(),
                "earnings": float(earnings),
                "average_rating": float(lawyer.average_rating),
                "total_reviews": lawyer.total_reviews,
            }
        )


class ClientAnalyticsView(APIView):
    permission_classes = [IsClient]

    def get(self, request):
        client = ClientProfile.objects.filter(user=request.user).first()
        if not client:
            return Response({"active_cases": 0, "upcoming_appointments": 0, "total_spent": 0})
        today = timezone.localdate()
        spent = (
            Payment.objects.filter(client=client, status=PaymentStatus.SUCCESS).aggregate(
                total=Sum("amount")
            )["total"]
            or 0
        )
        return Response(
            {
                "active_cases": Case.objects.filter(client=client)
                .exclude(status__in=[CaseStatus.CLOSED, CaseStatus.ARCHIVED])
                .count(),
                "upcoming_appointments": Appointment.objects.filter(
                    client=client,
                    scheduled_date__gte=today,
                    status__in=[AppointmentStatus.PENDING, AppointmentStatus.CONFIRMED],
                ).count(),
                "total_spent": float(spent),
                "pending_invoices": Invoice.objects.filter(
                    client=client, status__in=[InvoiceStatus.ISSUED, InvoiceStatus.OVERDUE]
                ).count(),
            }
        )


class FinanceAnalyticsView(APIView):
    permission_classes = [IsFinanceOrAdmin]

    def get(self, request):
        total_revenue = (
            Payment.objects.filter(status=PaymentStatus.SUCCESS).aggregate(total=Sum("amount"))["total"] or 0
        )
        refunded_total = (
            Refund.objects.filter(status=Refund.RefundStatus.PROCESSED).aggregate(total=Sum("amount"))[
                "total"
            ]
            or 0
        )
        outstanding_total = (
            Invoice.objects.filter(status__in=[InvoiceStatus.ISSUED, InvoiceStatus.OVERDUE]).aggregate(
                total=Sum("total_amount")
            )["total"]
            or 0
        )
        return Response(
            {
                "total_revenue": float(total_revenue),
                "successful_transactions": Payment.objects.filter(status=PaymentStatus.SUCCESS).count(),
                "failed_payments": Payment.objects.filter(status=PaymentStatus.FAILED).count(),
                "total_refunded": float(refunded_total),
                "outstanding_invoices_amount": float(outstanding_total),
                "outstanding_invoices_count": Invoice.objects.filter(
                    status__in=[InvoiceStatus.ISSUED, InvoiceStatus.OVERDUE]
                ).count(),
            }
        )
