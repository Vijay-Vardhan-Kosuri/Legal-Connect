"""Serializers for AvailabilitySlot and Appointment with overlap validation."""
from rest_framework import serializers
from .models import Appointment, AppointmentStatus, AvailabilitySlot


def has_appointment_conflict(lawyer, scheduled_date, start_time, end_time, exclude_id=None):
    """Return True if an active appointment overlaps the requested time window."""
    blocking_statuses = [
        AppointmentStatus.PENDING,
        AppointmentStatus.CONFIRMED,
        AppointmentStatus.RESCHEDULED,
    ]
    qs = Appointment.objects.filter(
        lawyer=lawyer,
        scheduled_date=scheduled_date,
        status__in=blocking_statuses,
        start_time__lt=end_time,
        end_time__gt=start_time,
    )
    if exclude_id:
        qs = qs.exclude(id=exclude_id)
    return qs.exists()


class AvailabilitySlotSerializer(serializers.ModelSerializer):
    lawyer_name = serializers.CharField(source="lawyer.user.full_name", read_only=True)

    class Meta:
        model = AvailabilitySlot
        fields = [
            "id",
            "lawyer",
            "lawyer_name",
            "day_of_week",
            "specific_date",
            "start_time",
            "end_time",
            "slot_duration_minutes",
            "is_active",
        ]
        read_only_fields = ["lawyer"]

    def validate(self, attrs):
        if attrs["start_time"] >= attrs["end_time"]:
            raise serializers.ValidationError("End time must be after start time.")
        return attrs


class AppointmentSerializer(serializers.ModelSerializer):
    client_name = serializers.CharField(source="client.user.full_name", read_only=True)
    client_email = serializers.EmailField(source="client.user.email", read_only=True)
    lawyer_name = serializers.CharField(source="lawyer.user.full_name", read_only=True)
    lawyer_city = serializers.CharField(source="lawyer.city", read_only=True)

    class Meta:
        model = Appointment
        fields = [
            "id",
            "appointment_number",
            "client",
            "client_name",
            "client_email",
            "lawyer",
            "lawyer_name",
            "lawyer_city",
            "scheduled_date",
            "start_time",
            "end_time",
            "consultation_type",
            "status",
            "reason",
            "notes",
            "meeting_link",
            "fee_amount",
            "is_paid",
            "cancellation_reason",
            "reminder_sent",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "appointment_number",
            "status",
            "fee_amount",
            "is_paid",
            "reminder_sent",
            "created_at",
            "updated_at",
        ]
        extra_kwargs = {
            "client": {"required": False},
        }

    def validate(self, attrs):
        start_time = attrs.get("start_time")
        end_time = attrs.get("end_time")
        scheduled_date = attrs.get("scheduled_date")
        lawyer = attrs.get("lawyer")

        if start_time and end_time and start_time >= end_time:
            raise serializers.ValidationError("Appointment end time must be after start time.")

        if lawyer and scheduled_date and start_time and end_time:
            exclude_id = self.instance.id if self.instance else None
            if has_appointment_conflict(lawyer, scheduled_date, start_time, end_time, exclude_id=exclude_id):
                raise serializers.ValidationError(
                    "Selected time slot conflicts with an existing appointment for this lawyer."
                )
        return attrs
