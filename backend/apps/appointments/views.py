"""Views for AvailabilitySlot and Appointment booking & lifecycle."""
from django.db import transaction
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from apps.audit.services import log_audit_event
from apps.clients.models import ClientProfile
from apps.lawyers.models import LawyerProfile
from apps.permissions.models import RoleChoices
from apps.permissions.permissions import (
    CanAccessAppointment,
    IsActiveVerifiedUser,
    IsLawyer,
    get_user_role_name,
    require_roles,
)
from .models import Appointment, AppointmentStatus, AvailabilitySlot
from .serializers import (
    AppointmentSerializer,
    AvailabilitySlotSerializer,
    has_appointment_conflict,
)


class AvailabilitySlotViewSet(viewsets.ModelViewSet):
    queryset = AvailabilitySlot.objects.select_related("lawyer__user").all()
    serializer_class = AvailabilitySlotSerializer
    filterset_fields = ["lawyer", "day_of_week", "is_active"]

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [AllowAny()]
        return [
            require_roles(
                RoleChoices.SUPER_ADMIN,
                RoleChoices.ADMIN,
                RoleChoices.LAWYER,
                RoleChoices.RECEPTIONIST,
            )()
        ]

    def perform_create(self, serializer):
        role_name = get_user_role_name(self.request.user)
        if role_name == RoleChoices.LAWYER:
            lawyer = LawyerProfile.objects.get(user=self.request.user)
        else:
            lawyer_id = self.request.data.get("lawyer")
            lawyer = LawyerProfile.objects.get(id=lawyer_id)
        serializer.save(lawyer=lawyer)


class AppointmentViewSet(viewsets.ModelViewSet):
    """Appointment booking, conflict prevention, and lifecycle management."""

    queryset = Appointment.objects.select_related("client__user", "lawyer__user").all()
    serializer_class = AppointmentSerializer
    permission_classes = [IsActiveVerifiedUser, CanAccessAppointment]
    filterset_fields = ["status", "consultation_type", "scheduled_date", "lawyer", "client", "is_paid"]
    search_fields = ["appointment_number", "reason", "client__user__first_name", "lawyer__user__first_name"]
    ordering_fields = ["scheduled_date", "start_time", "created_at"]

    def get_queryset(self):
        qs = super().get_queryset()
        role_name = get_user_role_name(self.request.user)
        if role_name in (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN, RoleChoices.RECEPTIONIST):
            return qs
        if role_name == RoleChoices.LAWYER:
            return qs.filter(lawyer__user=self.request.user)
        if role_name == RoleChoices.CLIENT:
            return qs.filter(client__user=self.request.user)
        if role_name == RoleChoices.LEGAL_ASSISTANT:
            return qs.filter(lawyer__assistants__user=self.request.user)
        return qs.none()

    @transaction.atomic
    def perform_create(self, serializer):
        role_name = get_user_role_name(self.request.user)
        if role_name == RoleChoices.CLIENT:
            client, _ = ClientProfile.objects.get_or_create(user=self.request.user)
        else:
            client = serializer.validated_data.get("client")
            if not client:
                client, _ = ClientProfile.objects.get_or_create(user=self.request.user)

        lawyer = serializer.validated_data["lawyer"]
        scheduled_date = serializer.validated_data["scheduled_date"]
        start_time = serializer.validated_data["start_time"]
        end_time = serializer.validated_data["end_time"]

        if has_appointment_conflict(lawyer, scheduled_date, start_time, end_time):
            from rest_framework.exceptions import ValidationError

            raise ValidationError("This slot is already booked for the selected lawyer.")

        apt = serializer.save(
            client=client,
            created_by=self.request.user,
            fee_amount=lawyer.consultation_fee,
        )
        log_audit_event(
            actor=self.request.user,
            action="APPOINTMENT_BOOKED",
            resource_type="Appointment",
            resource_id=apt.appointment_number,
            request=self.request,
        )

    @action(detail=True, methods=["post"], url_path="confirm")
    def confirm(self, request, pk=None):
        apt = self.get_object()
        role_name = get_user_role_name(request.user)
        if role_name == RoleChoices.CLIENT:
            return Response({"detail": "Clients cannot confirm appointments."}, status=status.HTTP_403_FORBIDDEN)
        apt.status = AppointmentStatus.CONFIRMED
        if apt.consultation_type == "ONLINE" and not apt.meeting_link:
            apt.meeting_link = f"https://meet.legalconnect.local/{apt.appointment_number.lower()}"
        apt.save(update_fields=["status", "meeting_link", "updated_at"])
        return Response(AppointmentSerializer(apt).data)

    @action(detail=True, methods=["post"], url_path="reject")
    def reject(self, request, pk=None):
        apt = self.get_object()
        role_name = get_user_role_name(request.user)
        if role_name == RoleChoices.CLIENT:
            return Response({"detail": "Clients cannot reject appointments."}, status=status.HTTP_403_FORBIDDEN)
        apt.status = AppointmentStatus.REJECTED
        apt.cancellation_reason = request.data.get("reason", "Rejected by lawyer/staff.")
        apt.save(update_fields=["status", "cancellation_reason", "updated_at"])
        return Response(AppointmentSerializer(apt).data)

    @action(detail=True, methods=["post"], url_path="cancel")
    def cancel(self, request, pk=None):
        apt = self.get_object()
        apt.status = AppointmentStatus.CANCELLED
        apt.cancellation_reason = request.data.get("reason", "Cancelled by user.")
        apt.save(update_fields=["status", "cancellation_reason", "updated_at"])
        return Response(AppointmentSerializer(apt).data)

    @action(detail=True, methods=["post"], url_path="reschedule")
    @transaction.atomic
    def reschedule(self, request, pk=None):
        apt = self.get_object()
        new_date = request.data.get("scheduled_date")
        new_start = request.data.get("start_time")
        new_end = request.data.get("end_time")
        if not (new_date and new_start and new_end):
            return Response(
                {"detail": "scheduled_date, start_time, and end_time are required."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        if has_appointment_conflict(apt.lawyer, new_date, new_start, new_end, exclude_id=apt.id):
            return Response(
                {"detail": "Requested reschedule slot conflicts with an existing appointment."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        apt.scheduled_date = new_date
        apt.start_time = new_start
        apt.end_time = new_end
        apt.status = AppointmentStatus.RESCHEDULED
        apt.save()
        return Response(AppointmentSerializer(apt).data)

    @action(detail=True, methods=["post"], permission_classes=[IsLawyer], url_path="complete")
    def complete(self, request, pk=None):
        apt = self.get_object()
        apt.status = AppointmentStatus.COMPLETED
        apt.save(update_fields=["status", "updated_at"])
        return Response(AppointmentSerializer(apt).data)
