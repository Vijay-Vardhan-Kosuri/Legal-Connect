"""Serializers for AuditLog and SystemSetting."""
from rest_framework import serializers
from .models import AuditLog, SystemSetting


class AuditLogSerializer(serializers.ModelSerializer):
    actor_email = serializers.CharField(source="actor.email", read_only=True, default=None)
    actor_name = serializers.SerializerMethodField()

    class Meta:
        model = AuditLog
        fields = [
            "id",
            "actor",
            "actor_email",
            "actor_name",
            "action",
            "resource_type",
            "resource_id",
            "ip_address",
            "details",
            "status_code",
            "created_at",
        ]

    def get_actor_name(self, obj):
        return obj.actor.full_name if obj.actor else "System"


class SystemSettingSerializer(serializers.ModelSerializer):
    class Meta:
        model = SystemSetting
        fields = [
            "id",
            "key",
            "value",
            "category",
            "description",
            "is_public",
            "updated_by",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["updated_by", "created_at", "updated_at"]
