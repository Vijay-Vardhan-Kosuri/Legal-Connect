"""Serializers for ClientProfile, LegalAssistantProfile, and SupportTicket."""
from rest_framework import serializers
from .models import ClientProfile, LegalAssistantProfile, SupportTicket


class ClientProfileSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(source="user.id", read_only=True)
    full_name = serializers.CharField(source="user.full_name", read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)
    phone = serializers.CharField(source="user.phone", read_only=True)

    class Meta:
        model = ClientProfile
        fields = [
            "id",
            "user_id",
            "full_name",
            "email",
            "phone",
            "company_name",
            "occupation",
            "city",
            "state",
            "emergency_contact_name",
            "emergency_contact_phone",
            "preferred_consultation_mode",
            "created_at",
            "updated_at",
        ]


class LegalAssistantProfileSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(source="user.full_name", read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)
    supervising_lawyer_name = serializers.CharField(
        source="supervising_lawyer.user.full_name", read_only=True, default=None
    )

    class Meta:
        model = LegalAssistantProfile
        fields = [
            "id",
            "user",
            "full_name",
            "email",
            "supervising_lawyer",
            "supervising_lawyer_name",
            "qualification",
            "department",
            "can_schedule_appointments",
            "can_manage_documents",
            "created_at",
        ]


class SupportTicketSerializer(serializers.ModelSerializer):
    user_email = serializers.CharField(source="user.email", read_only=True)

    class Meta:
        model = SupportTicket
        fields = [
            "id",
            "user",
            "user_email",
            "subject",
            "category",
            "description",
            "status",
            "priority",
            "assigned_admin",
            "resolution_notes",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["user", "assigned_admin", "created_at", "updated_at"]
