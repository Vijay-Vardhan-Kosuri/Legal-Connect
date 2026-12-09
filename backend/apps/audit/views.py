"""API views for AuditLog and SystemSetting."""
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from apps.permissions.permissions import IsAdminOrSuperAdmin, IsSuperAdmin
from .models import AuditLog, SystemSetting
from .serializers import AuditLogSerializer, SystemSettingSerializer
from .services import log_audit_event


class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    """Read-only viewset for security audit logs."""

    queryset = AuditLog.objects.select_related("actor").all()
    serializer_class = AuditLogSerializer
    permission_classes = [IsAdminOrSuperAdmin]
    filterset_fields = ["action", "resource_type", "status_code"]
    search_fields = ["action", "resource_type", "resource_id", "actor__email"]
    ordering_fields = ["created_at", "status_code"]


class SystemSettingViewSet(viewsets.ModelViewSet):
    """Manage platform settings (Super Admin write, public read for public keys)."""

    queryset = SystemSetting.objects.all()
    serializer_class = SystemSettingSerializer
    filterset_fields = ["category", "is_public"]
    search_fields = ["key", "description"]

    def get_permissions(self):
        if self.action in ("list", "retrieve") and self.request.query_params.get("public") == "true":
            return [AllowAny()]
        if self.action in ("list", "retrieve"):
            return [IsAdminOrSuperAdmin()]
        return [IsSuperAdmin()]

    def get_queryset(self):
        qs = super().get_queryset()
        if not (self.request.user and self.request.user.is_authenticated):
            return qs.filter(is_public=True)
        return qs

    def perform_create(self, serializer):
        instance = serializer.save(updated_by=self.request.user)
        log_audit_event(
            actor=self.request.user,
            action="SETTING_CREATED",
            resource_type="SystemSetting",
            resource_id=instance.key,
            request=self.request,
        )

    def perform_update(self, serializer):
        instance = serializer.save(updated_by=self.request.user)
        log_audit_event(
            actor=self.request.user,
            action="SETTING_UPDATED",
            resource_type="SystemSetting",
            resource_id=instance.key,
            request=self.request,
        )
