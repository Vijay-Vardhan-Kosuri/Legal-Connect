"""Views for Client profiles, Legal Assistants, and Support Tickets."""
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from apps.permissions.models import RoleChoices
from apps.permissions.permissions import (
    IsActiveVerifiedUser,
    IsAdminOrSuperAdmin,
    IsClient,
    get_user_role_name,
    require_roles,
)
from .models import ClientProfile, LegalAssistantProfile, SupportTicket
from .serializers import (
    ClientProfileSerializer,
    LegalAssistantProfileSerializer,
    SupportTicketSerializer,
)


class ClientProfileViewSet(viewsets.ModelViewSet):
    queryset = ClientProfile.objects.select_related("user").all()
    serializer_class = ClientProfileSerializer
    search_fields = ["user__first_name", "user__last_name", "user__email", "city", "company_name"]

    def get_permissions(self):
        if self.action == "me":
            return [IsClient()]
        return [
            require_roles(
                RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN, RoleChoices.LAWYER, RoleChoices.RECEPTIONIST
            )()
        ]

    @action(detail=False, methods=["get", "patch"], permission_classes=[IsClient], url_path="me")
    def me(self, request):
        profile, _ = ClientProfile.objects.get_or_create(user=request.user)
        if request.method == "GET":
            return Response(ClientProfileSerializer(profile).data)
        serializer = ClientProfileSerializer(profile, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class LegalAssistantProfileViewSet(viewsets.ModelViewSet):
    queryset = LegalAssistantProfile.objects.select_related("user", "supervising_lawyer__user").all()
    serializer_class = LegalAssistantProfileSerializer

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [
                require_roles(
                    RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN, RoleChoices.LAWYER, RoleChoices.LEGAL_ASSISTANT
                )()
            ]
        return [IsAdminOrSuperAdmin()]


class SupportTicketViewSet(viewsets.ModelViewSet):
    queryset = SupportTicket.objects.select_related("user", "assigned_admin").all()
    serializer_class = SupportTicketSerializer
    permission_classes = [IsActiveVerifiedUser]
    filterset_fields = ["status", "priority", "category"]

    def get_queryset(self):
        qs = super().get_queryset()
        role_name = get_user_role_name(self.request.user)
        if role_name in (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN):
            return qs
        return qs.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
