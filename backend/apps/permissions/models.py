"""RBAC Role and Permission models for LegalConnect."""
from django.db import models


class RoleChoices(models.TextChoices):
    SUPER_ADMIN = "SUPER_ADMIN", "Super Admin"
    ADMIN = "ADMIN", "Admin"
    LAWYER = "LAWYER", "Lawyer"
    CLIENT = "CLIENT", "Client"
    LEGAL_ASSISTANT = "LEGAL_ASSISTANT", "Legal Assistant / Paralegal"
    RECEPTIONIST = "RECEPTIONIST", "Receptionist"
    FINANCE_MANAGER = "FINANCE_MANAGER", "Finance Manager"


class Permission(models.Model):
    """Granular permission definition for a module action."""

    codename = models.CharField(max_length=100, unique=True, db_index=True)
    name = models.CharField(max_length=150)
    module = models.CharField(max_length=50, db_index=True)
    description = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["module", "codename"]

    def __str__(self):
        return f"{self.module}:{self.codename}"


class Role(models.Model):
    """Enterprise role with assigned permissions."""

    name = models.CharField(
        max_length=40,
        choices=RoleChoices.choices,
        unique=True,
        db_index=True,
    )
    display_name = models.CharField(max_length=100)
    description = models.TextField(blank=True, default="")
    is_system_role = models.BooleanField(default=True)
    permissions = models.ManyToManyField(
        Permission,
        through="RolePermission",
        related_name="roles",
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.display_name

    def has_permission(self, codename: str) -> bool:
        if self.name == RoleChoices.SUPER_ADMIN:
            return True
        return self.permissions.filter(codename=codename).exists()


class RolePermission(models.Model):
    """Through model linking roles and permissions."""

    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name="role_permissions")
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE, related_name="role_permissions")
    granted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("role", "permission")
        ordering = ["role__name", "permission__codename"]

    def __str__(self):
        return f"{self.role.name} -> {self.permission.codename}"
