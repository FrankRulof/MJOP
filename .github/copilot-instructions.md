# Copilot / AI assistant instructions for this repo

This is a small Django project (created with Django 5.2.x). The goal of these notes is to give an AI coding assistant the exact, actionable project knowledge needed to be productive quickly.

- **Project root:** repository root contains `manage.py`, `mjop/` (Django project), `templates/`, `static/`, `data/`, and a `db.sqlite3` file.
- **Django settings:** `mjop/settings.py` is authoritative. Note:
  - `DATABASES` is configured for PostgreSQL (NAME=`mjop_db`, USER=`mjop_user`, PASSWORD=`ticuser`, HOST=`127.0.0.1`, PORT=`5432`). A `db.sqlite3` file exists in the repo but is not referenced by the current settings — verify which DB to use before running migrations.
  - `MEDIA_ROOT` = `data/media` and `STATIC_ROOT` = `data/static` (production). `STATICFILES_DIRS` includes `BASE_DIR / "static"` for local development.
  - `SECRET_KEY` and `DEBUG=True` are present in the file — do not publish production secrets or flip `DEBUG` without justification.

- **Entry points & routing:**
  - Use `python manage.py` (the usual Django CLI) to run commands.
  - `mjop/urls.py` handles the main routes: admin at `/admin/` and authentication views (login/logout) using templates under `templates/registration/`.

- **Templates & static conventions:**
  - Global templates live in `templates/` (see `templates/base.html`). Templates expect `{% block title %}` and `{% block content %}`.
  - Login template is `templates/registration/login.html` — useful example for form rendering and structure.
  - Static development files live in `static/` (referenced in `settings.py` via `STATICFILES_DIRS`). Production static files are collected into `data/static` by `collectstatic`.

- **Common developer workflows (explicit commands / PowerShell examples):**
  - Create & activate venv (PowerShell):
    ```powershell
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    ```
  - Install dependencies (repo has no `requirements.txt`; at minimum install Django and DB driver):
    ```powershell
    pip install "django~=5.2" psycopg2-binary
    ```
  - Apply migrations / create superuser / run server:
    ```powershell
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver
    ```
  - If you intend to use the provided SQLite file instead of Postgres, replace the `DATABASES` block in `mjop/settings.py` with a `sqlite3` configuration (or set an environment-specific settings file).
  - Collect static for production: `python manage.py collectstatic` (will populate `data/static`).

- **Project-specific patterns & gotchas (do not assume defaults):**
  - `settings.py` mixes `pathlib.Path` and `os.path` and _reassigns_ `BASE_DIR` twice — be careful when constructing new paths; prefer the existing `MEDIA_ROOT`/`STATIC_ROOT` conventions.
  - There are no custom apps listed in `INSTALLED_APPS` yet — when adding an app, remember to add it to `INSTALLED_APPS` and include URLs in `mjop/urls.py`.
  - Authentication is wired to Django's built-in `LoginView`/`LogoutView` and uses `LOGIN_URL` and `LOGIN_REDIRECT_URL` values set in `settings.py`.

- **Integration points & external dependencies:**
  - Database: default is PostgreSQL on `127.0.0.1:5432` with credentials in `mjop/settings.py`.
  - Static/media files: file uploads go to `data/media` and static files are served from `data/static` in production.

- **Where to look for changes & examples:**
  - Routing & auth examples: `mjop/urls.py` and `templates/registration/login.html`.
  - App & deployment configuration: `mjop/settings.py` (DB, static/media, templates).
  - Dev entrypoint: `manage.py`.

- **What to change or check before making DB or deploy changes:**
  - Confirm whether the team uses the bundled `db.sqlite3` or the Postgres configuration — do not run `migrate` against the wrong DB without a backup.
  - Remove or rotate the hard-coded `SECRET_KEY` before production use and set `DEBUG=False`.

If anything in these notes is unclear or you want me to expand an area (for example, add common PR checklist rules, or a `requirements.txt` and a local dev `docker-compose` snippet), tell me which section to expand and I'll iterate.
