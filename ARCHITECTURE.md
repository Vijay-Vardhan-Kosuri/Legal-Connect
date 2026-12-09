# System Architecture

LegalConnect follows a modular monorepo architecture:

- **`frontend/`**: React 18 SPA bundled with Vite, styled with Tailwind CSS (green, cream, warm neutral, muted gold palette), using React Router, Axios with JWT refresh interceptors, React Hook Form + Zod, and Recharts.
- **`backend/`**: Django 5 + Django REST Framework API organized into 15 cohesive domain apps (`accounts`, `permissions`, `lawyers`, `clients`, `appointments`, `cases`, `documents`, `hearings`, `messaging`, `payments`, `invoicing`, `notifications`, `reviews`, `analytics`, `audit`), plus Django Channels WebSocket consumers and Celery background tasks.
- **`scripts/`**: Two-developer PR automation (`developer_1.py`, `developer_2.py`), `task_registry.json`, `github_config.json`, `count_loc.py`, and `count_tests.py`.
- **`.github/workflows/`**: Automated CI/CD pipelines targeting `main`.
