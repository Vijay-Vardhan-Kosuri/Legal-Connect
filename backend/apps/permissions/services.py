"""RBAC seeding and permission resolution services."""
from django.db import transaction
from .models import Permission, Role, RoleChoices, RolePermission


PERMISSION_CATALOG = [
    # Users & RBAC
    ("users.view", "View Users", "users", "View user accounts"),
    ("users.manage", "Manage Users", "users", "Create, update, suspend, or activate users"),
    ("rbac.view", "View Roles & Permissions", "rbac", "View RBAC definitions"),
    ("rbac.manage", "Manage Roles & Permissions", "rbac", "Modify roles and permissions"),
    # Lawyers
    ("lawyers.view", "View Lawyers", "lawyers", "Browse verified lawyer profiles"),
    ("lawyers.manage_own", "Manage Own Lawyer Profile", "lawyers", "Edit own lawyer profile and credentials"),
    ("lawyers.verify", "Verify Lawyers", "lawyers", "Approve or reject lawyer verification requests"),
    # Clients
    ("clients.view", "View Clients", "clients", "View client profiles"),
    ("clients.manage_own", "Manage Own Client Profile", "clients", "Update own client profile"),
    # Appointments
    ("appointments.view", "View Appointments", "appointments", "View authorized appointments"),
    ("appointments.book", "Book Appointments", "appointments", "Book new appointments"),
    ("appointments.manage", "Manage Appointments", "appointments", "Confirm, reject, or cancel appointments"),
    ("appointments.availability", "Manage Availability", "appointments", "Configure lawyer availability slots"),
    # Cases
    ("cases.view", "View Authorized Cases", "cases", "View assigned or owned legal cases"),
    ("cases.create", "Create Cases", "cases", "Register new legal cases"),
    ("cases.manage", "Manage Cases", "cases", "Update case status, notes, and assignments"),
    ("cases.assign", "Assign Cases", "cases", "Assign lawyers or legal assistants to cases"),
    # Documents
    ("documents.view", "View Case Documents", "documents", "View and download authorized case documents"),
    ("documents.upload", "Upload Case Documents", "documents", "Upload new documents and versions"),
    ("documents.delete", "Delete Case Documents", "documents", "Archive or delete case documents"),
    # Hearings
    ("hearings.view", "View Hearings", "hearings", "View hearing schedules"),
    ("hearings.manage", "Manage Hearings", "hearings", "Schedule and update hearings"),
    # Messaging
    ("messaging.view", "View Messages", "messaging", "View authorized conversations"),
    ("messaging.send", "Send Messages", "messaging", "Send messages in authorized conversations"),
    # Payments & Invoicing
    ("payments.view", "View Payments", "payments", "View payment transactions"),
    ("payments.initiate", "Initiate Payments", "payments", "Initiate consultation payments"),
    ("payments.refund", "Process Refunds", "payments", "Approve and process payment refunds"),
    ("invoicing.view", "View Invoices", "invoicing", "View and download invoices"),
    ("invoicing.manage", "Generate Invoices", "invoicing", "Create and manage invoices"),
    # Reviews & Notifications
    ("reviews.create", "Submit Reviews", "reviews", "Submit reviews for completed appointments"),
    ("reviews.moderate", "Moderate Reviews", "reviews", "Approve or hide client reviews"),
    ("notifications.view", "View Notifications", "notifications", "View own notifications"),
    # Analytics, Audit & Settings
    ("analytics.admin", "View Admin Analytics", "analytics", "View platform-wide analytics"),
    ("analytics.lawyer", "View Lawyer Analytics", "analytics", "View personal lawyer analytics"),
    ("analytics.client", "View Client Analytics", "analytics", "View personal client analytics"),
    ("analytics.finance", "View Finance Analytics", "analytics", "View revenue and financial analytics"),
    ("audit.view", "View Audit Logs", "audit", "Review system audit logs"),
    ("settings.manage", "Manage System Settings", "settings", "Configure platform settings"),
]

ROLE_MATRIX = {
    RoleChoices.SUPER_ADMIN: [c[0] for c in PERMISSION_CATALOG],
    RoleChoices.ADMIN: [
        "users.view", "users.manage", "rbac.view",
        "lawyers.view", "lawyers.verify",
        "clients.view",
        "appointments.view", "appointments.manage",
        "cases.view", "cases.manage", "cases.assign",
        "documents.view",
        "hearings.view",
        "messaging.view",
        "payments.view", "invoicing.view",
        "reviews.moderate", "notifications.view",
        "analytics.admin", "audit.view",
    ],
    RoleChoices.LAWYER: [
        "lawyers.view", "lawyers.manage_own",
        "clients.view",
        "appointments.view", "appointments.manage", "appointments.availability",
        "cases.view", "cases.create", "cases.manage", "cases.assign",
        "documents.view", "documents.upload", "documents.delete",
        "hearings.view", "hearings.manage",
        "messaging.view", "messaging.send",
        "payments.view", "invoicing.view", "invoicing.manage",
        "notifications.view", "analytics.lawyer",
    ],
    RoleChoices.CLIENT: [
        "lawyers.view",
        "clients.manage_own",
        "appointments.view", "appointments.book", "appointments.manage",
        "cases.view",
        "documents.view", "documents.upload",
        "hearings.view",
        "messaging.view", "messaging.send",
        "payments.view", "payments.initiate", "invoicing.view",
        "reviews.create", "notifications.view", "analytics.client",
    ],
    RoleChoices.LEGAL_ASSISTANT: [
        "lawyers.view", "clients.view",
        "appointments.view", "appointments.manage",
        "cases.view", "cases.manage",
        "documents.view", "documents.upload",
        "hearings.view", "hearings.manage",
        "messaging.view", "messaging.send",
        "notifications.view",
    ],
    RoleChoices.RECEPTIONIST: [
        "lawyers.view", "clients.view",
        "appointments.view", "appointments.book", "appointments.manage",
        "messaging.view", "messaging.send",
        "notifications.view",
    ],
    RoleChoices.FINANCE_MANAGER: [
        "payments.view", "payments.refund",
        "invoicing.view", "invoicing.manage",
        "notifications.view", "analytics.finance",
    ],
}

ROLE_DESCRIPTIONS = {
    RoleChoices.SUPER_ADMIN: (
        "Super Admin",
        "Complete system access, RBAC configuration, and audit oversight.",
    ),
    RoleChoices.ADMIN: (
        "Admin",
        "Platform operations, lawyer verification, user support, and dispute management.",
    ),
    RoleChoices.LAWYER: (
        "Lawyer",
        "Legal practitioner managing profiles, availability, cases, hearings, and billing.",
    ),
    RoleChoices.CLIENT: (
        "Client",
        "Legal services client booking consultations and tracking assigned cases.",
    ),
    RoleChoices.LEGAL_ASSISTANT: (
        "Legal Assistant / Paralegal",
        "Supports authorized lawyers with assigned cases and documents.",
    ),
    RoleChoices.RECEPTIONIST: (
        "Receptionist",
        "Front-desk scheduling, confirmations, and client contact coordination.",
    ),
    RoleChoices.FINANCE_MANAGER: (
        "Finance Manager",
        "Manages payments, invoices, refunds, and financial reporting.",
    ),
}


@transaction.atomic
def seed_roles_and_permissions():
    """Idempotently seed all 7 enterprise roles and their permissions."""
    perm_map = {}
    for codename, name, module, description in PERMISSION_CATALOG:
        perm, _ = Permission.objects.update_or_create(
            codename=codename,
            defaults={"name": name, "module": module, "description": description},
        )
        perm_map[codename] = perm

    roles = {}
    for role_code, (display_name, desc) in ROLE_DESCRIPTIONS.items():
        role, _ = Role.objects.update_or_create(
            name=role_code,
            defaults={
                "display_name": display_name,
                "description": desc,
                "is_system_role": True,
            },
        )
        desired_codes = set(ROLE_MATRIX.get(role_code, []))
        RolePermission.objects.filter(role=role).exclude(permission__codename__in=desired_codes).delete()
        for code in desired_codes:
            RolePermission.objects.get_or_create(role=role, permission=perm_map[code])
        roles[role_code] = role
    return roles
