"""Views for Invoice management and PDF download."""
from django.http import HttpResponse
from rest_framework import viewsets
from rest_framework.decorators import action
from apps.lawyers.models import LawyerProfile
from apps.permissions.models import RoleChoices
from apps.permissions.permissions import IsActiveVerifiedUser, get_user_role_name, require_roles
from .models import Invoice
from .serializers import InvoiceSerializer
from .services import generate_invoice_pdf


class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.select_related("client__user", "lawyer__user", "payment").all()
    serializer_class = InvoiceSerializer
    filterset_fields = ["status", "client", "lawyer"]
    search_fields = ["invoice_number", "title", "client__user__email"]

    def get_permissions(self):
        if self.action in ("create", "update", "partial_update", "destroy"):
            return [
                require_roles(
                    RoleChoices.SUPER_ADMIN,
                    RoleChoices.ADMIN,
                    RoleChoices.LAWYER,
                    RoleChoices.FINANCE_MANAGER,
                )()
            ]
        return [IsActiveVerifiedUser()]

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

    def perform_create(self, serializer):
        role_name = get_user_role_name(self.request.user)
        lawyer = serializer.validated_data.get("lawyer")
        if role_name == RoleChoices.LAWYER and not lawyer:
            lawyer = LawyerProfile.objects.filter(user=self.request.user).first()
        serializer.save(created_by=self.request.user, lawyer=lawyer)

    @action(detail=True, methods=["get"], url_path="pdf")
    def download_pdf(self, request, pk=None):
        invoice = self.get_object()
        pdf_bytes = generate_invoice_pdf(invoice)
        response = HttpResponse(pdf_bytes, content_type="application/pdf")
        response["Content-Disposition"] = f'attachment; filename="{invoice.invoice_number}.pdf"'
        return response
