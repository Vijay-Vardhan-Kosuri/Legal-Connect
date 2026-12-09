# Testing Guide

LegalConnect includes 150 executable test files:
- **90 Backend Pytest files** (`backend/tests/unit/`, `rbac/`, `api/`, `integration/`)
- **50 Frontend Vitest + RTL files** (`frontend/src/tests/components/`, `pages/`, `utils/`)
- **10 Playwright E2E spec files** (`frontend/e2e/`)

Run all checks:
```bash
cd backend && pytest
cd frontend && npm test
python scripts/count_tests.py
```
