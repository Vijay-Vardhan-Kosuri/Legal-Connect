# LegalConnect API Documentation (`/api/v1/`)

## Health
- `GET /api/health/` — Service health check.

## Authentication & Users (`/api/v1/auth/`)
- `POST /register/` — Register Client or Lawyer.
- `POST /login/` — Obtain JWT access & refresh tokens + user payload.
- `POST /refresh/` — Refresh access token.
- `POST /logout/` — Blacklist refresh token.
- `POST /verify-email/`, `POST /forgot-password/`, `POST /reset-password/`
- `GET/PATCH /me/` — Retrieve or update current user profile.
- `GET/POST /users/`, `POST /users/{id}/suspend/`, `POST /users/{id}/activate/`

## RBAC (`/api/v1/rbac/`)
- `GET /roles/`, `PUT /roles/{id}/permissions/`, `POST /roles/seed/`, `GET /permissions/`

## Lawyers & Clients (`/api/v1/lawyers/`, `/api/v1/clients/`)
- `GET /lawyers/` — Public verified directory with `city`, `specialization`, `min_experience`, `max_fee`, `search`.
- `POST /lawyers/{id}/verify/` — Admin approve/reject.
- `GET/POST /clients/support-tickets/`

## Appointments (`/api/v1/appointments/`)
- `GET/POST /appointments/` — Conflict-checked booking.
- `POST /appointments/{id}/confirm|reject|cancel|reschedule|complete/`
- `GET/POST /appointments/availability/`

## Cases, Documents & Hearings
- `GET/POST /cases/`, `POST /cases/{id}/update-status/`, `GET/POST /cases/{id}/notes/`, `POST /cases/{id}/assign/`
- `GET/POST /documents/`, `POST /documents/{id}/new-version/`, `GET /documents/{id}/download/`, `GET /documents/{id}/access-logs/`
- `GET/POST /hearings/`

## Messaging, Payments, Invoicing, Notifications, Reviews, Analytics & Audit
- `GET/POST /messaging/conversations/`, `GET/POST /messaging/conversations/{id}/messages/`, `POST /messaging/conversations/{id}/mark-read/`
- `POST /payments/initiate/`, `POST /payments/{id}/verify/`, `GET/POST /payments/refunds/`, `POST /payments/refunds/{id}/process/`
- `GET/POST /invoices/`, `GET /invoices/{id}/pdf/`
- `GET /notifications/`, `POST /notifications/{id}/read/`, `POST /notifications/read-all/`
- `GET/POST /reviews/`, `POST /reviews/{id}/moderate/`
- `GET /analytics/admin|lawyer|client|finance/`
- `GET /audit/logs/`, `GET/POST /audit/settings/`
