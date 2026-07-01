# My Tennis Club Django Project

A simple Django project for managing student/member records in a tennis club context. The app exposes a small CRUD-style API for creating, reading, updating, and deleting student data.

## Features

- Django-based web application
- Basic member/student record management
- JSON-based API endpoints for CRUD operations
- PostgreSQL database configuration
- Admin interface included

## Project Structure

- `members/` — main app with models, views, URLs, and migrations
- `my_tennis_club1/` — project settings and routing
- `manage.py` — Django management entry point

## Tech Stack

- Python 3.12+
- Django 4.2+
- PostgreSQL

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/vighs08/djangolearning.git
cd djangolearning
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the database

This project expects a PostgreSQL database. Create one and update the database settings in `my_tennis_club1/settings.py` if needed.

Example:

```sql
CREATE DATABASE my_tennis1_db;
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open your browser at:

```text
http://127.0.0.1:8000/
```

## API Example

The app exposes a student management endpoint at `/members/`.

- Get a student:

```bash
curl "http://127.0.0.1:8000/members/?student_id=123"
```

- Create a student:

```bash
curl -X POST http://127.0.0.1:8000/members/ \
  -H "Content-Type: application/json" \
  -d '{"student_id":"123","firstname":"John","lastname":"Doe"}'
```

## Admin Panel

You can access the Django admin panel at:

```text
http://127.0.0.1:8000/admin/
```

Create a superuser with:

```bash
python manage.py createsuperuser
```

## License

This project is open-source and available under the MIT License.
