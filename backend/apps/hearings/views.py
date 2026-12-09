"""Views for Hearing schedules and calendar filtering."""
from django.db.models import Q
from rest_framework import viewsets
from apps.permissions.models import RoleChoices
from apps.permissions.permissions import (
    IsActiveVerifiedUser,
    get_user_role_name,
    require_roles,
)
from .models import Hearing
from .serializers import HearingSerializer


class HearingViewSet(viewsets.ModelViewSet):
    queryset = Hearing.objects.select_related("case__client__user", "case__primary_lawyer__user").all()
    serializer_class = HearingSerializer
    filterset_fields = ["case", "status", "hearing_date"]
    search_fields = ["title", "court_name", "judge_name", "case__case_number"]
    ordering_fields = ["hearing_date", "hearing_time"]

    def get_permissions(self):
        if self.action in ("create", "update", "partial_update", "destroy"):
            return [
                require_roles(
                    RoleChoices.SUPER_ADMIN,
                    RoleChoices.ADMIN,
                    RoleChoices.LAWYER,
                    RoleChoices.LEGAL_ASSISTANT,
                )()
            ]
        return [IsActiveVerifiedUser()]

    def get_queryset(self):
        qs = super().get_queryset()
        role_name = get_user_role_name(self.request.user)
        if role_name in (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN):
            return qs
        if role_name in (RoleChoices.RECEPTIONIST, RoleChoices.FINANCE_MANAGER):
            return qs.none()
        if role_name == RoleChoices.LAWYER:
            return qs.filter(
                Q(case__primary_lawyer__user=self.request.user)
                | Q(case__assignments__user=self.request.user, case__assignments__is_active=True)
            ).distinct()
        if role_name == RoleChoices.CLIENT:
            return qs.filter(case__client__user=self.request.user)
        if role_name == RoleChoices.LEGAL_ASSISTANT:
            return qs.filter(
                case__assignments__user=self.request.user, case__assignments__is_active=True
            ).distinct()
        return qs.none()

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
