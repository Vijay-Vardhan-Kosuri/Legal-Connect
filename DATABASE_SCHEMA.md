# Database Schema

LegalConnect uses a normalized relational schema (MySQL 8.0+ primary, SQLite for isolated CI/unit testing):

- **Accounts & RBAC**: `User`, `UserProfile`, `EmailVerificationToken`, `PasswordResetToken`, `Role`, `Permission`, `RolePermission`
- **Practitioners & Clients**: `LawyerProfile`, `LawyerSpecialization`, `LawyerCredential`, `ClientProfile`, `LegalAssistantProfile`, `SupportTicket`
- **Scheduling**: `AvailabilitySlot`, `Appointment`
- **Legal Operations**: `CaseCategory`, `Case`, `CaseAssignment`, `CaseNote`, `CaseUpdate`, `Hearing`
- **Documents**: `CaseDocument`, `DocumentVersion`, `DocumentAccessLog`
- **Communications & Alerts**: `Conversation`, `Message`, `MessageAttachment`, `Notification`
- **Billing & Reviews**: `Payment`, `Refund`, `Invoice`, `Review`
- **Governance**: `AuditLog`, `SystemSetting`
