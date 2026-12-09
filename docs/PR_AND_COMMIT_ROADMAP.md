# LegalConnect — 110 Natural PRs & Commits Roadmap

> **Branching Policy:** Only `main` exists as a permanent branch. There are **no** `develop`, `developer1`, or `developer2` static branches. Every PR is created from a short-lived feature branch (`feat/dev1-*` or `feat/dev2-*`) and targets `main` directly after CI checks pass.

## How Developers Execute Tasks with Personal Access Tokens

```bash
# Developer 1
export DEVELOPER_1_GITHUB_TOKEN=ghp_your_token_here
python scripts/developer_1.py list-tasks
python scripts/developer_1.py execute-task DEV1-PR-001
python scripts/developer_1.py create-pr DEV1-PR-001

# Developer 2
export DEVELOPER_2_GITHUB_TOKEN=ghp_your_token_here
python scripts/developer_2.py list-tasks
python scripts/developer_2.py execute-task DEV2-PR-001
python scripts/developer_2.py create-pr DEV2-PR-001
```

**Total Planned PRs & Commits:** 110 (55 Developer 1 + 55 Developer 2)

---

## Developer 1 — Core Platform & Client Experience (55 PRs)

| ID | Feature Branch | Commit Message | PR Target |
|---|---|---|---|
| `DEV1-PR-001` | `feat/dev1-001-auth-user-model` | `feat(core): Implement custom email-based User and UserProfile models [DEV1-PR-001]` | `main` |
| `DEV1-PR-002` | `feat/dev1-002-auth-jwt-login` | `feat(core): Add JWT login, refresh, and token blacklisting on logout [DEV1-PR-002]` | `main` |
| `DEV1-PR-003` | `feat/dev1-003-auth-register-flow` | `feat(core): Implement Client and Lawyer registration with role provisioning [DEV1-PR-003]` | `main` |
| `DEV1-PR-004` | `feat/dev1-004-auth-email-verify` | `feat(core): Add one-time EmailVerificationToken and verification endpoint [DEV1-PR-004]` | `main` |
| `DEV1-PR-005` | `feat/dev1-005-auth-password-reset` | `feat(core): Implement forgot-password and reset-password token workflow [DEV1-PR-005]` | `main` |
| `DEV1-PR-006` | `feat/dev1-006-auth-change-password` | `feat(core): Add authenticated change-password endpoint with validation [DEV1-PR-006]` | `main` |
| `DEV1-PR-007` | `feat/dev1-007-auth-admin-users` | `feat(core): Add Admin user management viewset with suspend and activate [DEV1-PR-007]` | `main` |
| `DEV1-PR-008` | `feat/dev1-008-rbac-role-models` | `feat(core): Create Role, Permission, and RolePermission RBAC models [DEV1-PR-008]` | `main` |
| `DEV1-PR-009` | `feat/dev1-009-rbac-seed-catalog` | `feat(core): Seed 7 enterprise roles and 37 granular module permissions [DEV1-PR-009]` | `main` |
| `DEV1-PR-010` | `feat/dev1-010-rbac-drf-classes` | `feat(core): Implement reusable DRF role and object-level permission classes [DEV1-PR-010]` | `main` |
| `DEV1-PR-011` | `feat/dev1-011-rbac-api-endpoints` | `feat(core): Expose RBAC role and permission management APIs [DEV1-PR-011]` | `main` |
| `DEV1-PR-012` | `feat/dev1-012-lawyers-models` | `feat(core): Implement LawyerProfile, Specialization, and Credential models [DEV1-PR-012]` | `main` |
| `DEV1-PR-013` | `feat/dev1-013-lawyers-directory-api` | `feat(core): Build searchable and filterable public lawyer directory API [DEV1-PR-013]` | `main` |
| `DEV1-PR-014` | `feat/dev1-014-lawyers-verification` | `feat(core): Implement admin lawyer verification approval/rejection workflow [DEV1-PR-014]` | `main` |
| `DEV1-PR-015` | `feat/dev1-015-lawyers-credentials-api` | `feat(core): Add lawyer credential upload and verification status tracking [DEV1-PR-015]` | `main` |
| `DEV1-PR-016` | `feat/dev1-016-clients-models` | `feat(core): Create ClientProfile, LegalAssistantProfile, and SupportTicket models [DEV1-PR-016]` | `main` |
| `DEV1-PR-017` | `feat/dev1-017-clients-api` | `feat(core): Implement client profile and support ticket REST endpoints [DEV1-PR-017]` | `main` |
| `DEV1-PR-018` | `feat/dev1-018-appointments-models` | `feat(core): Create AvailabilitySlot and Appointment models [DEV1-PR-018]` | `main` |
| `DEV1-PR-019` | `feat/dev1-019-appointments-conflict` | `feat(core): Add transaction-safe overlapping appointment conflict detection [DEV1-PR-019]` | `main` |
| `DEV1-PR-020` | `feat/dev1-020-appointments-booking` | `feat(core): Implement appointment booking and client/lawyer scoping [DEV1-PR-020]` | `main` |
| `DEV1-PR-021` | `feat/dev1-021-appointments-lifecycle` | `feat(core): Add confirm, reject, cancel, reschedule, and complete actions [DEV1-PR-021]` | `main` |
| `DEV1-PR-022` | `feat/dev1-022-seed-command` | `feat(core): Create idempotent seed_legalconnect management command [DEV1-PR-022]` | `main` |
| `DEV1-PR-023` | `feat/dev1-023-fe-tailwind-theme` | `feat(core): Configure LegalConnect green, cream, and gold Tailwind theme [DEV1-PR-023]` | `main` |
| `DEV1-PR-024` | `feat/dev1-024-fe-api-client` | `feat(core): Build Axios client with JWT Bearer and 401 refresh interceptor [DEV1-PR-024]` | `main` |
| `DEV1-PR-025` | `feat/dev1-025-fe-auth-context` | `feat(core): Implement AuthContext with role and permission helpers [DEV1-PR-025]` | `main` |
| `DEV1-PR-026` | `feat/dev1-026-fe-toast-context` | `feat(core): Add global ToastContext for user feedback notifications [DEV1-PR-026]` | `main` |
| `DEV1-PR-027` | `feat/dev1-027-fe-rbac-nav` | `feat(core): Build 7-role dynamic sidebar navigation configuration [DEV1-PR-027]` | `main` |
| `DEV1-PR-028` | `feat/dev1-028-fe-dashboard-layout` | `feat(core): Create responsive collapsible DashboardLayout with notifications [DEV1-PR-028]` | `main` |
| `DEV1-PR-029` | `feat/dev1-029-fe-landing-page` | `feat(core): Build enterprise LegalConnect landing page [DEV1-PR-029]` | `main` |
| `DEV1-PR-030` | `feat/dev1-030-fe-login-page` | `feat(core): Implement LoginPage with Zod validation and 7-role demo login [DEV1-PR-030]` | `main` |
| `DEV1-PR-031` | `feat/dev1-031-fe-register-page` | `feat(core): Build RegisterPage for Client and Lawyer onboarding [DEV1-PR-031]` | `main` |
| `DEV1-PR-032` | `feat/dev1-032-fe-lawyer-directory` | `feat(core): Create LawyerDirectoryPage with city, fee, and specialty filters [DEV1-PR-032]` | `main` |
| `DEV1-PR-033` | `feat/dev1-033-fe-lawyer-detail` | `feat(core): Build LawyerDetailPage with reviews and live booking form [DEV1-PR-033]` | `main` |
| `DEV1-PR-034` | `feat/dev1-034-fe-appointments-page` | `feat(core): Implement AppointmentsPage with lifecycle actions and pay button [DEV1-PR-034]` | `main` |
| `DEV1-PR-035` | `feat/dev1-035-fe-availability-page` | `feat(core): Build AvailabilityPage for weekly lawyer consultation slots [DEV1-PR-035]` | `main` |
| `DEV1-PR-036` | `feat/dev1-036-fe-settings-page` | `feat(core): Implement Profile Settings page for personal details [DEV1-PR-036]` | `main` |
| `DEV1-PR-037` | `feat/dev1-037-fe-routing` | `feat(core): Configure protected routes and role-aware navigation in App.jsx [DEV1-PR-037]` | `main` |
| `DEV1-PR-038` | `feat/dev1-038-fe-status-badge` | `feat(core): Create reusable StatusBadge component for all workflows [DEV1-PR-038]` | `main` |
| `DEV1-PR-039` | `feat/dev1-039-fe-stat-card` | `feat(core): Create reusable StatCard KPI component [DEV1-PR-039]` | `main` |
| `DEV1-PR-040` | `feat/dev1-040-fe-empty-state` | `feat(core): Create reusable EmptyState placeholder component [DEV1-PR-040]` | `main` |
| `DEV1-PR-041` | `feat/dev1-041-test-auth-unit` | `feat(core): Add unit tests for UserManager, profiles, and auth tokens [DEV1-PR-041]` | `main` |
| `DEV1-PR-042` | `feat/dev1-042-test-rbac-unit` | `feat(core): Add unit tests for 7-role RBAC models and permission catalog [DEV1-PR-042]` | `main` |
| `DEV1-PR-043` | `feat/dev1-043-test-lawyers-unit` | `feat(core): Add unit tests for LawyerProfile, specializations, and credentials [DEV1-PR-043]` | `main` |
| `DEV1-PR-044` | `feat/dev1-044-test-appointments-unit` | `feat(core): Add unit tests for appointment numbers and conflict detection [DEV1-PR-044]` | `main` |
| `DEV1-PR-045` | `feat/dev1-045-test-rbac-boundaries` | `feat(core): Add RBAC boundary tests for all 7 roles and escalation blocks [DEV1-PR-045]` | `main` |
| `DEV1-PR-046` | `feat/dev1-046-test-auth-api` | `feat(core): Add API tests for register, login, logout, and password reset [DEV1-PR-046]` | `main` |
| `DEV1-PR-047` | `feat/dev1-047-test-lawyers-api` | `feat(core): Add API tests for lawyer directory filters and verification [DEV1-PR-047]` | `main` |
| `DEV1-PR-048` | `feat/dev1-048-test-appointments-api` | `feat(core): Add API tests for booking, rescheduling, and availability [DEV1-PR-048]` | `main` |
| `DEV1-PR-049` | `feat/dev1-049-test-fe-components` | `feat(core): Add Vitest tests for StatusBadge, StatCard, and EmptyState [DEV1-PR-049]` | `main` |
| `DEV1-PR-050` | `feat/dev1-050-test-fe-rbac-utils` | `feat(core): Add Vitest tests for all 7 role navigation menus [DEV1-PR-050]` | `main` |
| `DEV1-PR-051` | `feat/dev1-051-test-fe-auth-pages` | `feat(core): Add Vitest render tests for Landing, Login, and Register pages [DEV1-PR-051]` | `main` |
| `DEV1-PR-052` | `feat/dev1-052-test-fe-discovery` | `feat(core): Add Vitest tests for LawyerDirectory and Appointments pages [DEV1-PR-052]` | `main` |
| `DEV1-PR-053` | `feat/dev1-053-e2e-client-journey` | `feat(core): Add Playwright E2E spec for client discovery and booking [DEV1-PR-053]` | `main` |
| `DEV1-PR-054` | `feat/dev1-054-e2e-lawyer-journey` | `feat(core): Add Playwright E2E spec for lawyer workspace [DEV1-PR-054]` | `main` |
| `DEV1-PR-055` | `feat/dev1-055-docs-rbac-guide` | `feat(core): Document 7-role RBAC matrix and object-level isolation [DEV1-PR-055]` | `main` |

---

## Developer 2 — Legal Operations & Business Management (55 PRs)

| ID | Feature Branch | Commit Message | PR Target |
|---|---|---|---|
| `DEV2-PR-001` | `feat/dev2-001-cases-models` | `feat(ops): Implement CaseCategory, Case, CaseAssignment, CaseNote, and CaseUpdate [DEV2-PR-001]` | `main` |
| `DEV2-PR-002` | `feat/dev2-002-cases-api` | `feat(ops): Build CaseViewSet with strict lawyer-client-paralegal isolation [DEV2-PR-002]` | `main` |
| `DEV2-PR-003` | `feat/dev2-003-cases-workflow` | `feat(ops): Add case status transitions, progress tracking, and notes API [DEV2-PR-003]` | `main` |
| `DEV2-PR-004` | `feat/dev2-004-documents-models` | `feat(ops): Implement CaseDocument, DocumentVersion, and DocumentAccessLog [DEV2-PR-004]` | `main` |
| `DEV2-PR-005` | `feat/dev2-005-documents-validation` | `feat(ops): Add file extension and size validation for secure uploads [DEV2-PR-005]` | `main` |
| `DEV2-PR-006` | `feat/dev2-006-documents-api` | `feat(ops): Build versioned document upload, download, and audit log endpoints [DEV2-PR-006]` | `main` |
| `DEV2-PR-007` | `feat/dev2-007-hearings-models` | `feat(ops): Create Hearing model for court dates and bench tracking [DEV2-PR-007]` | `main` |
| `DEV2-PR-008` | `feat/dev2-008-hearings-api` | `feat(ops): Implement role-scoped HearingViewSet for case calendars [DEV2-PR-008]` | `main` |
| `DEV2-PR-009` | `feat/dev2-009-messaging-models` | `feat(ops): Create Conversation, Message, and MessageAttachment models [DEV2-PR-009]` | `main` |
| `DEV2-PR-010` | `feat/dev2-010-messaging-api` | `feat(ops): Build threaded messaging API with read/unread tracking [DEV2-PR-010]` | `main` |
| `DEV2-PR-011` | `feat/dev2-011-messaging-ws` | `feat(ops): Add Django Channels ChatConsumer for real-time messaging [DEV2-PR-011]` | `main` |
| `DEV2-PR-012` | `feat/dev2-012-payments-models` | `feat(ops): Implement Payment and Refund models without raw card storage [DEV2-PR-012]` | `main` |
| `DEV2-PR-013` | `feat/dev2-013-payments-razorpay` | `feat(ops): Add Razorpay test-mode order creation and HMAC verification [DEV2-PR-013]` | `main` |
| `DEV2-PR-014` | `feat/dev2-014-payments-api` | `feat(ops): Build payment initiation, verification, and refund processing APIs [DEV2-PR-014]` | `main` |
| `DEV2-PR-015` | `feat/dev2-015-invoicing-models` | `feat(ops): Create Invoice model with automatic GST and total calculation [DEV2-PR-015]` | `main` |
| `DEV2-PR-016` | `feat/dev2-016-invoicing-pdf` | `feat(ops): Implement ReportLab PDF invoice generator service [DEV2-PR-016]` | `main` |
| `DEV2-PR-017` | `feat/dev2-017-invoicing-api` | `feat(ops): Build InvoiceViewSet with PDF download endpoint [DEV2-PR-017]` | `main` |
| `DEV2-PR-018` | `feat/dev2-018-notifications-models` | `feat(ops): Create Notification model for in-app and email alerts [DEV2-PR-018]` | `main` |
| `DEV2-PR-019` | `feat/dev2-019-notifications-celery` | `feat(ops): Add Celery email task and create_notification helper [DEV2-PR-019]` | `main` |
| `DEV2-PR-020` | `feat/dev2-020-notifications-ws` | `feat(ops): Implement Channels NotificationConsumer and read-all API [DEV2-PR-020]` | `main` |
| `DEV2-PR-021` | `feat/dev2-021-reviews-models` | `feat(ops): Create Review model with automatic lawyer rating recalculation [DEV2-PR-021]` | `main` |
| `DEV2-PR-022` | `feat/dev2-022-reviews-api` | `feat(ops): Add appointment-linked review validation and admin moderation [DEV2-PR-022]` | `main` |
| `DEV2-PR-023` | `feat/dev2-023-analytics-api` | `feat(ops): Build Admin, Lawyer, Client, and Finance analytics endpoints [DEV2-PR-023]` | `main` |
| `DEV2-PR-024` | `feat/dev2-024-audit-models` | `feat(ops): Create AuditLog and SystemSetting models with indexes [DEV2-PR-024]` | `main` |
| `DEV2-PR-025` | `feat/dev2-025-audit-api` | `feat(ops): Implement AuditLogViewSet, SystemSettingViewSet, and error handler [DEV2-PR-025]` | `main` |
| `DEV2-PR-026` | `feat/dev2-026-fe-dashboard-page` | `feat(ops): Build role-aware DashboardPage with Recharts and live KPIs [DEV2-PR-026]` | `main` |
| `DEV2-PR-027` | `feat/dev2-027-fe-cases-page` | `feat(ops): Implement CasesPage with search and case registration modal [DEV2-PR-027]` | `main` |
| `DEV2-PR-028` | `feat/dev2-028-fe-case-detail` | `feat(ops): Build CaseDetailPage with status updates, notes, and timeline [DEV2-PR-028]` | `main` |
| `DEV2-PR-029` | `feat/dev2-029-fe-documents-page` | `feat(ops): Implement DocumentsPage for uploads and secure downloads [DEV2-PR-029]` | `main` |
| `DEV2-PR-030` | `feat/dev2-030-fe-calendar-page` | `feat(ops): Build CalendarPage for scheduling and viewing court hearings [DEV2-PR-030]` | `main` |
| `DEV2-PR-031` | `feat/dev2-031-fe-messaging-page` | `feat(ops): Implement MessagingPage for client-lawyer conversations [DEV2-PR-031]` | `main` |
| `DEV2-PR-032` | `feat/dev2-032-fe-billing-page` | `feat(ops): Build BillingPage for transactions and PDF invoice downloads [DEV2-PR-032]` | `main` |
| `DEV2-PR-033` | `feat/dev2-033-fe-reports-page` | `feat(ops): Implement ReportsPage with Recharts analytics visualizations [DEV2-PR-033]` | `main` |
| `DEV2-PR-034` | `feat/dev2-034-fe-admin-verify` | `feat(ops): Build AdminVerificationsPage for lawyer credential approval [DEV2-PR-034]` | `main` |
| `DEV2-PR-035` | `feat/dev2-035-fe-admin-users` | `feat(ops): Implement AdminUsersPage for account suspension and activation [DEV2-PR-035]` | `main` |
| `DEV2-PR-036` | `feat/dev2-036-fe-admin-rbac` | `feat(ops): Build AdminRbacAuditPage for role matrix and audit logs [DEV2-PR-036]` | `main` |
| `DEV2-PR-037` | `feat/dev2-037-test-cases-unit` | `feat(ops): Add unit tests for case numbers, assignments, notes, and updates [DEV2-PR-037]` | `main` |
| `DEV2-PR-038` | `feat/dev2-038-test-documents-unit` | `feat(ops): Add unit tests for document validation and access logs [DEV2-PR-038]` | `main` |
| `DEV2-PR-039` | `feat/dev2-039-test-payments-unit` | `feat(ops): Add unit tests for Razorpay HMAC verification and refunds [DEV2-PR-039]` | `main` |
| `DEV2-PR-040` | `feat/dev2-040-test-invoicing-unit` | `feat(ops): Add unit tests for GST calculation and ReportLab PDF output [DEV2-PR-040]` | `main` |
| `DEV2-PR-041` | `feat/dev2-041-test-case-isolation` | `feat(ops): Add RBAC isolation tests for cases, documents, and billing [DEV2-PR-041]` | `main` |
| `DEV2-PR-042` | `feat/dev2-042-test-cases-api` | `feat(ops): Add API tests for case CRUD, status updates, and notes [DEV2-PR-042]` | `main` |
| `DEV2-PR-043` | `feat/dev2-043-test-documents-api` | `feat(ops): Add API tests for document upload and versioning [DEV2-PR-043]` | `main` |
| `DEV2-PR-044` | `feat/dev2-044-test-billing-api` | `feat(ops): Add API tests for Razorpay payments, refunds, and PDF invoices [DEV2-PR-044]` | `main` |
| `DEV2-PR-045` | `feat/dev2-045-test-messaging-api` | `feat(ops): Add API tests for conversations, hearings, and reviews [DEV2-PR-045]` | `main` |
| `DEV2-PR-046` | `feat/dev2-046-test-integration-flows` | `feat(ops): Add end-to-end backend integration tests for core workflows [DEV2-PR-046]` | `main` |
| `DEV2-PR-047` | `feat/dev2-047-test-fe-ops-pages` | `feat(ops): Add Vitest tests for Cases, Documents, Calendar, and Billing [DEV2-PR-047]` | `main` |
| `DEV2-PR-048` | `feat/dev2-048-test-fe-admin-pages` | `feat(ops): Add Vitest tests for Admin, Reports, and Audit pages [DEV2-PR-048]` | `main` |
| `DEV2-PR-049` | `feat/dev2-049-e2e-admin-finance` | `feat(ops): Add Playwright E2E specs for Admin and Finance journeys [DEV2-PR-049]` | `main` |
| `DEV2-PR-050` | `feat/dev2-050-e2e-paralegal-billing` | `feat(ops): Add Playwright E2E specs for Paralegal and Billing journeys [DEV2-PR-050]` | `main` |
| `DEV2-PR-051` | `feat/dev2-051-ci-workflows` | `feat(ops): Configure GitHub Actions CI, security, and code quality workflows [DEV2-PR-051]` | `main` |
| `DEV2-PR-052` | `feat/dev2-052-loc-test-counters` | `feat(ops): Add LOC and test-file verification scripts [DEV2-PR-052]` | `main` |
| `DEV2-PR-053` | `feat/dev2-053-docs-api-schema` | `feat(ops): Write API_DOCUMENTATION.md and DATABASE_SCHEMA.md [DEV2-PR-053]` | `main` |
| `DEV2-PR-054` | `feat/dev2-054-docs-architecture` | `feat(ops): Write ARCHITECTURE.md, SECURITY.md, and TESTING_GUIDE.md [DEV2-PR-054]` | `main` |
| `DEV2-PR-055` | `feat/dev2-055-docs-readme` | `feat(ops): Write comprehensive README.md and CONTRIBUTING.md [DEV2-PR-055]` | `main` |
