# Security Architecture

- **Authentication**: Argon2/PBKDF2 password hashing via Django, JWT access/refresh tokens with rotation and blacklisting on logout.
- **Authorization**: Backend-enforced 7-role RBAC and object-level isolation (`CanAccessCase`, `CanAccessDocument`, `CanAccessAppointment`).
- **Confidentiality**: Case records and internal notes/documents are isolated from Receptionists, Finance Managers, and unrelated Lawyers/Clients.
- **Payments**: Raw card details are never stored; Razorpay test-mode orders use HMAC-SHA256 signature verification.
- **Audit Trail**: Sensitive actions (registrations, logins, suspensions, case creation, document uploads/downloads, payments) are logged to `AuditLog`.
- **Secrets**: All credentials are loaded via environment variables (`.env.example`); no secrets or tokens are committed.
