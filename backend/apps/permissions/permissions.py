"""Reusable DRF permission classes enforcing 7-role RBAC and object-level isolation."""
from rest_framework.permissions import BasePermission
from .models import RoleChoices


def get_user_role_name(user):
    """Safely extract the user's role name."""
    if not user or not user.is_authenticated:
        return None
    if getattr(user, "is_suspended", False):
        return None
    if getattr(user, "is_superuser", False):
        return RoleChoices.SUPER_ADMIN
    role = getattr(user, "role", None)
    return role.name if role else None


class IsActiveVerifiedUser(BasePermission):
    """Ensure the authenticated user is active and not suspended."""

    message = "Account is inactive or suspended."

    def has_permission(self, request, view):
        user = request.user
        return bool(
            user
            and user.is_authenticated
            and user.is_active
            and not getattr(user, "is_suspended", False)
        )


class RoleRequired(IsActiveVerifiedUser):
    """Allow access only to users holding one of the specified roles."""

    allowed_roles = ()

    def has_permission(self, request, view):
        if not super().has_permission(request, view):
            return False
        role_name = get_user_role_name(request.user)
        if role_name == RoleChoices.SUPER_ADMIN:
            return True
        allowed = getattr(view, "allowed_roles", self.allowed_roles)
        return role_name in allowed


def require_roles(*roles):
    """Factory returning a DRF permission class for the given roles."""

    class _DynamicRolePermission(RoleRequired):
        allowed_roles = tuple(roles)

    _DynamicRolePermission.__name__ = f"RequireRoles_{'_'.join(roles)}"
    return _DynamicRolePermission


class HasPermissionCodename(IsActiveVerifiedUser):
    """Check if the user's role grants a specific permission codename."""

    required_permission = None

    def has_permission(self, request, view):
        if not super().has_permission(request, view):
            return False
        user = request.user
        if getattr(user, "is_superuser", False):
            return True
        role = getattr(user, "role", None)
        if not role:
            return False
        codename = getattr(view, "required_permission", self.required_permission)
        if not codename:
            return True
        return role.has_permission(codename)


class IsSuperAdmin(RoleRequired):
    allowed_roles = (RoleChoices.SUPER_ADMIN,)


class IsAdminOrSuperAdmin(RoleRequired):
    allowed_roles = (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN)


class IsLawyer(RoleRequired):
    allowed_roles = (RoleChoices.LAWYER,)


class IsClient(RoleRequired):
    allowed_roles = (RoleChoices.CLIENT,)


class IsFinanceOrAdmin(RoleRequired):
    allowed_roles = (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN, RoleChoices.FINANCE_MANAGER)


class CanAccessCase(IsActiveVerifiedUser):
    """Object-level permission for legal cases: strict isolation for confidential data."""

    def has_object_permission(self, request, view, obj):
        role_name = get_user_role_name(request.user)
        if role_name in (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN):
            return True
        if role_name in (RoleChoices.RECEPTIONIST, RoleChoices.FINANCE_MANAGER):
            return False
        if role_name == RoleChoices.LAWYER:
            return (
                obj.primary_lawyer and obj.primary_lawyer.user_id == request.user.id
            ) or obj.assignments.filter(user_id=request.user.id, is_active=True).exists()
        if role_name == RoleChoices.CLIENT:
            return obj.client and obj.client.user_id == request.user.id
        if role_name == RoleChoices.LEGAL_ASSISTANT:
            return obj.assignments.filter(user_id=request.user.id, is_active=True).exists()
        return False


class CanAccessDocument(IsActiveVerifiedUser):
    """Object-level permission for case documents."""

    def has_object_permission(self, request, view, obj):
        role_name = get_user_role_name(request.user)
        if role_name in (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN):
            return True
        if role_name in (RoleChoices.RECEPTIONIST, RoleChoices.FINANCE_MANAGER):
            return obj.explicit_shared_users.filter(id=request.user.id).exists()
        case = obj.case
        if role_name == RoleChoices.LAWYER:
            return (
                case.primary_lawyer and case.primary_lawyer.user_id == request.user.id
            ) or case.assignments.filter(user_id=request.user.id, is_active=True).exists()
        if role_name == RoleChoices.CLIENT:
            if obj.is_internal_only:
                return False
            return case.client and case.client.user_id == request.user.id
        if role_name == RoleChoices.LEGAL_ASSISTANT:
            return case.assignments.filter(user_id=request.user.id, is_active=True).exists()
        return False


class CanAccessAppointment(IsActiveVerifiedUser):
    """Object-level permission for appointments."""

    def has_object_permission(self, request, view, obj):
        role_name = get_user_role_name(request.user)
        if role_name in (RoleChoices.SUPER_ADMIN, RoleChoices.ADMIN, RoleChoices.RECEPTIONIST):
            return True
        if role_name == RoleChoices.LAWYER:
            return obj.lawyer and obj.lawyer.user_id == request.user.id
        if role_name == RoleChoices.CLIENT:
            return obj.client and obj.client.user_id == request.user.id
        if role_name == RoleChoices.LEGAL_ASSISTANT:
            return obj.lawyer and obj.lawyer.assistants.filter(user_id=request.user.id).exists()
        return False
