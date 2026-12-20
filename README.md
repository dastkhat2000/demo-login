# Streaming Platform API — Demo

A small FastAPI demo for user registration, login, JWT authentication, and profile management. The demo uses SQLite and does not require Docker.

## Requirements

- Python 3.10+
- pip

## Windows PowerShell setup

Run these commands from the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and replace the example secret with a strong random value. Generate one with:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Paste the generated value after `SECRET_KEY=` in `.env`.

## Run the API

From the repository root, with the virtual environment activated:

```powershell
uvicorn app.main:app --reload
```

Open:

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/users/health

The SQLite database file (`streaming.db`) is created in the repository root on first startup. Tables that do not exist are created automatically. For an existing database with schema changes, use migrations rather than relying on `create_all`.

## Demo flow

1. Register a user with `POST /users/register`.
2. Log in with `POST /users/login`. The login form uses the email address in the `username` field, plus the password.
3. In Swagger UI, click **Authorize** and enter the returned bearer token.
4. Call `GET /users/me` to view the authenticated profile.
5. Call `PATCH /users/me` to update profile fields.

## Configuration

- `SECRET_KEY`: required signing key for JWTs.
- `DATABASE_URL`: optional SQLAlchemy async database URL. Defaults to a local SQLite database at `streaming.db`.

Do not commit your real `.env` file or production secrets.
