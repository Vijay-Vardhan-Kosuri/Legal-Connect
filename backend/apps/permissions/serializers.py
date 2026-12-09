"""Serializers for RBAC roles and permissions."""
from rest_framework import serializers
from .models import Permission, Role, RolePermission


class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = ["id", "codename", "name", "module", "description"]


class RoleSerializer(serializers.ModelSerializer):
    permissions = PermissionSerializer(many=True, read_only=True)
    permission_codenames = serializers.SerializerMethodField()

    class Meta:
        model = Role
        fields = [
            "id",
            "name",
            "display_name",
            "description",
            "is_system_role",
            "permissions",
            "permission_codenames",
            "created_at",
            "updated_at",
        ]

    def get_permission_codenames(self, obj):
        return list(obj.permissions.values_list("codename", flat=True))


class RolePermissionUpdateSerializer(serializers.Serializer):
    permission_codenames = serializers.ListField(
        child=serializers.CharField(max_length=100),
        allow_empty=True,
    )

    def update_role_permissions(self, role: Role):
        codenames = set(self.validated_data["permission_codenames"])
        perms = Permission.objects.filter(codename__in=codenames)
        RolePermission.objects.filter(role=role).delete()
        for perm in perms:
            RolePermission.objects.create(role=role, permission=perm)
        return role
