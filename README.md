# LegalConnect — Enterprise Lawyer Appointment & Case Management Platform

LegalConnect is a full-stack enterprise LegalTech SaaS platform connecting clients with verified advocates while providing confidential case management, versioned document vaults, court hearing calendars, client-counsel messaging, Razorpay test-mode billing, PDF invoicing, and 7-role RBAC analytics.

## Key Features

- **7-Role Enterprise RBAC**: Super Admin, Admin, Lawyer, Client, Legal Assistant / Paralegal, Receptionist, and Finance Manager with backend object-level isolation.
- **Lawyer Discovery & Verification**: Searchable directory with specialization, city, experience, fee filters, and Bar credential approval workflow.
- **Appointment Scheduling**: Real-time availability slots, online/in-person consultations, and transaction-safe overlap conflict prevention.
- **Case & Hearing Management**: Full litigation lifecycle, case assignments, internal/client notes, progress timeline, and court hearing calendar.
- **Confidential Document Vault**: Versioned uploads, file extension/size validation, and per-download access audit logging.
- **Payments & PDF Invoicing**: Razorpay test-mode order creation, HMAC-SHA256 signature verification, refund processing, and ReportLab PDF invoices.
- **Role-Scoped Analytics**: Interactive Recharts dashboards for Admin, Lawyer, Client, and Finance Manager.

## Technology Stack

- **Frontend**: React 18, Vite, Tailwind CSS, React Router, Axios, React Hook Form, Zod, Recharts, Lucide React
- **Backend**: Python, Django 5, Django REST Framework, SimpleJWT, Django Channels, Celery, Redis, ReportLab, Razorpay
- **Database**: MySQL 8.0+ (primary), SQLite (isolated CI/unit testing)
- **Testing & CI**: Pytest, Django Test Framework, Vitest, React Testing Library, Playwright, GitHub Actions

## Installation & Startup

### 1. Environment Configuration
```bash
cp .env.example .env
```

### 2. Backend Setup
```bash
cd backend
python -m venv venv
# Windows: .\venv\Scripts\activate  | Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_legalconnect
python manage.py runserver 8000
```

### 3. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

Open `http://127.0.0.1:5173` in your browser.

## Demo Accounts (Password: `LegalConnect@2026`)

| Role | Email |
|---|---|
| Super Admin | `superadmin@legalconnect.in` |
| Admin | `admin@legalconnect.in` |
| Lawyer | `lawyer1@legalconnect.in` |
| Client | `client1@legalconnect.in` |
| Legal Assistant | `paralegal@legalconnect.in` |
| Receptionist | `reception@legalconnect.in` |
| Finance Manager | `finance@legalconnect.in` |

## Testing Commands

```bash
# Backend Tests (90 files)
cd backend && pytest

# Frontend Unit & Component Tests (50 files)
cd frontend && npm test

# Frontend Production Build & Lint
cd frontend && npm run lint && npm run build

# Verify Test File Count (101-199) & Meaningful LOC
python scripts/count_tests.py
python scripts/count_loc.py
```

## GitHub Collaboration (Two-Developer Workflow)

Only `main` exists as a permanent branch. See [docs/PR_AND_COMMIT_ROADMAP.md](docs/PR_AND_COMMIT_ROADMAP.md) for all 110 planned PRs and [GITHUB_WORKFLOW.md](GITHUB_WORKFLOW.md) for automation usage with `DEVELOPER_1_GITHUB_TOKEN` and `DEVELOPER_2_GITHUB_TOKEN`.
