# Role-Based Access Control (RBAC) Documentation

LegalConnect enforces a 7-role RBAC architecture at both the API view level and the database queryset / object-permission level (`apps/permissions/permissions.py`).

## Roles

1. **SUPER_ADMIN**: Full system access, RBAC role/permission configuration, system settings, audit logs, and user management.
2. **ADMIN**: Lawyer credential verification, user activation/suspension, support tickets, review moderation, and operational analytics.
3. **LAWYER**: Profile & credential management, availability windows, appointment decisions, case creation/management, document uploads, hearing scheduling, and invoicing.
4. **CLIENT**: Lawyer discovery, appointment booking/rescheduling/cancellation, consultation payments, viewing own cases and client-visible documents, and submitting reviews.
5. **LEGAL_ASSISTANT**: Accesses only cases explicitly assigned via `CaseAssignment`, organizes documents, and assists with hearings/communications.
6. **RECEPTIONIST**: Manages appointment requests, confirmations, and lawyer availability without access to confidential case documents.
7. **FINANCE_MANAGER**: Manages payments, invoices, refunds, and financial analytics without unrestricted access to confidential case content.
