# MJOP

Small Django project for local development and testing.

Quickstart (local):

1. Create and activate a virtual environment (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install "django~=5.2" psycopg2-binary
```

2. Run migrations and start server:

```powershell
python manage.py migrate
python manage.py runserver
```

Notes:
- This repository contains a `fix/settings-local` branch that provides a sqlite fallback for local development.
- Production settings in `revert-to-postgres` use PostgreSQL — ensure DB credentials are configured before using.

See `.github/copilot-instructions.md` for repository-specific developer notes for AI assistants and contributors.
