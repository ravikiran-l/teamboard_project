# TeamBoard

Django + DRF + JWT backend for the assignment.

Setup
-----

1. Copy `.env.example` to `.env` and edit values as needed.

2. Start Postgres via Docker Compose:

```bash
docker compose up -d
```

3. Create and activate a Python virtualenv (Windows PowerShell example):

```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
```

4. Apply migrations and create a superuser:

```bash
python manage.py migrate
python manage.py createsuperuser
```

5. Seed KB entries (optional):

```bash
python manage.py seed_kb
```

6. Run the server:

```bash
python manage.py runserver
```

Postman
-------

Import `postman_collection.json` into Postman. Set `{{base_url}}` to `http://127.0.0.1:8000` and run the requests.

Notes
-----
- Database credentials are read from `.env`.
- Signals auto-create a `Company` with an `api_key` when a `User` is created.
