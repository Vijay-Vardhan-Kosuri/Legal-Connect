# Development Guide

1. Set `DB_ENGINE=mysql` (with MySQL 8.0 running) or `DB_ENGINE=sqlite` for local rapid development in `.env`.
2. Run `python manage.py migrate` and `python manage.py seed_legalconnect` in `backend/`.
3. Start the backend server: `python manage.py runserver 8000`.
4. Start the frontend dev server: `npm run dev` in `frontend/`.
5. Before committing, run `flake8 .` and `pytest` in `backend/`, and `npm run lint && npm test && npm run build` in `frontend/`.
