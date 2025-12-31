# Todo Django (MySQL, Raw SQL)

This repository contains a simple To-Do web application built with Django that uses raw SQL (no Django ORM) for task storage and a small JavaScript-powered template UI.

This README explains how HR or an evaluator can set up the project, run the server, run tests, and exercise the APIs.

## Quick Summary
- App type: Django (uses raw SQL via `django.db.connection`)
- UI: Templates under `tasks/templates/tasks/` (root UI at `/`)
- DB: MySQL (configured in `config/settings.py`)

## Requirements
- Python 3.10+ recommended
- MySQL server (running and accessible)
- On Windows you may need Visual C++ build tools for `mysqlclient` when using MySQL

## Prepare environment (Windows)
1. Create and activate a virtual environment:

```powershell
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

If `mysqlclient` fails to install on Windows, install the Visual C++ Build Tools or use a compatible wheel for your Python version.

## MySQL configuration
1. Create a database and a user (example SQL):

```sql
CREATE DATABASE todo_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'todo_user'@'localhost' IDENTIFIED BY 'change_me';
GRANT ALL PRIVILEGES ON todo_db.* TO 'todo_user'@'localhost';
FLUSH PRIVILEGES;
```

2. Edit `config/settings.py` to match the DB credentials (NAME, USER, PASSWORD, HOST, PORT). By default the project uses:

```python
ENGINE: 'django.db.backends.mysql'
NAME: 'todo_db'
USER: 'root'
PASSWORD: 'Admin@123'
HOST: 'localhost'
PORT: '3306'
```

3. On startup the app will ensure the `tasks` table exists using raw SQL in `tasks/apps.py`. No Django migrations or ORM models are required.

## Run the application

Start the Django development server:

```powershell
venv\Scripts\activate
python manage.py runserver
```

Open a browser to `http://127.0.0.1:8000/` to see the UI. The UI uses JavaScript to call the JSON API endpoints.

## Database configuration

### Option A — Use MySQL (recommended for production-like testing)
- Ensure MySQL is running and accessible.
- Edit `config/settings.py` if necessary to match your DB credentials (NAME, USER, PASSWORD, HOST, PORT).

On application startup the `tasks` table is automatically created via raw SQL in `tasks/apps.py` (this avoids using Django migrations or ORM as per the assignment requirement).



## Run the application

Start the Django development server:

```powershell
venv\Scripts\activate
python manage.py runserver
```

Open a browser to `http://127.0.0.1:8000/` to see the UI. The UI uses JavaScript to call the JSON API endpoints.

## API Endpoints
The API endpoints are documented in `docs/API.md`. Quick reference:

- `GET /api/tasks/` — list tasks
- `POST /api/tasks/create/` — create task (JSON body)
- `GET /api/tasks/<id>/` — retrieve a single task
- `PUT /api/tasks/<id>/update/` — update task (JSON body)
- `DELETE /api/tasks/<id>/delete/` — delete task

Example `curl` to create a task:

```bash
curl -X POST http://127.0.0.1:8000/api/tasks/create/ \
  -H "Content-Type: application/json" \
  -d '{"title":"Call HR","description":"Discuss offer","due_date":null,"status":"pending"}'
```

Responses are JSON objects. See `docs/API.md` for full request/response examples.

## Tests

Tests are written using `pytest` + `pytest-django`. To run them:

```powershell
venv\Scripts\activate
pytest -q
```

Notes:
- Ensure dependencies (`pytest`, `pytest-django`) are installed (they are listed in `requirements.txt`).
- If using MySQL, ensure the DB server is running and accessible. The app's `AppConfig.ready()` creates the `tasks` table automatically.

## Logging, errors and security
- Logging: basic logging to console is configured; errors produce JSON responses with an `error` key.
- Validation: basic validation exists (title required). `due_date` is accepted as a string and inserted directly — consider input normalization if strict date handling is required.
- Security: API views are decorated with `@csrf_exempt` to allow easier use from the JS front-end; there is no authentication. For production use, add proper authentication and CSRF protections.

## Troubleshooting
- `mysqlclient` install fails on Windows: install Visual C++ Build Tools or use the precompiled wheel for your Python version, or switch to SQLite.
- `pytest` not found: ensure `pip install -r requirements.txt` completed successfully and you are running in the activated virtualenv.
- Table creation errors: confirm DB credentials and permissions; check application logs for the `Could not ensure tasks table` message.

## Files of interest
- `tasks/views.py` — API endpoint implementations using raw SQL.
- `tasks/apps.py` — contains the table-creation logic executed on startup.
- `tasks/templates/tasks/index.html` — front-end UI for listing and creating tasks.
- `docs/API.md` — API documentation.

## Submission / Git
- Commit your changes and push to your git repository for submission. Include this README and `docs/API.md`.

## Contact / Notes
If you want, I can:
- Switch the default DB to SQLite and make the table-creation SQL compatible, so the evaluator can run the project without MySQL.
- Add a management command to create/drop the `tasks` table explicitly.

Please tell me which option you'd prefer and I will apply it.