"""RBAC API views."""
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Permission, Role
from .permissions import IsAdminOrSuperAdmin, IsSuperAdmin
from .serializers import (
    PermissionSerializer,
    RolePermissionUpdateSerializer,
    RoleSerializer,
)
from .services import seed_roles_and_permissions


class RoleViewSet(viewsets.ReadOnlyModelViewSet):
    """View and manage RBAC roles and their permissions."""

    queryset = Role.objects.prefetch_related("permissions").all()
    serializer_class = RoleSerializer
    permission_classes = [IsAdminOrSuperAdmin]
    pagination_class = None

    @action(
        detail=True,
        methods=["put", "patch"],
        permission_classes=[IsSuperAdmin],
        url_path="permissions",
    )
    def set_permissions(self, request, pk=None):
        role = self.get_object()
        serializer = RolePermissionUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.update_role_permissions(role)
        return Response(RoleSerializer(role).data)

    @action(
        detail=False,
        methods=["post"],
        permission_classes=[IsSuperAdmin],
        url_path="seed",
    )
    def seed(self, request):
        roles = seed_roles_and_permissions()
        return Response(
            {"message": f"Seeded {len(roles)} roles and permissions."},
            status=status.HTTP_200_OK,
        )


class PermissionViewSet(viewsets.ReadOnlyModelViewSet):
    """List all granular permissions."""

    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer
    permission_classes = [IsAdminOrSuperAdmin]
    pagination_class = None
