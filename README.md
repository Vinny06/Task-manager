# Personal Task Manager

A multi-user task management web app built with Django, following SDLC
principles (design → build → test → debug → iterate).

## Features
- User authentication (sign up, log in, log out) — each user only sees their own tasks
- Create, update, delete, and complete/reopen tasks
- Priority levels (Low / Medium / High) and status tracking (Pending / In Progress / Completed)
- Due dates with overdue highlighting
- Filtering by status/priority and search by title
- Pagination
- Django admin panel for data management
- Normalized relational schema via Django ORM (Task → owner FK to User)

## Tech Stack
Python · Django · MySQL (SQLite for local dev) · HTML · CSS · JavaScript-free (server-rendered templates)

## Setup

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser   # optional, for /admin/
python manage.py runserver
```

Visit http://127.0.0.1:8000

### Using MySQL instead of SQLite
```bash
pip install mysqlclient
export USE_MYSQL=1
export DB_NAME=taskmanager DB_USER=root DB_PASSWORD=yourpass DB_HOST=localhost DB_PORT=3306
python manage.py migrate
```

## Project Structure
```
taskmanager/
├── taskmanager/     # project settings, root URLs
├── tasks/           # the app: models, views, forms, templates
│   ├── models.py    # Task model (ORM)
│   ├── views.py     # CRUD views, auth-scoped querysets
│   ├── forms.py      # ModelForm + signup form
│   ├── urls.py
│   └── templates/tasks/
└── manage.py
```

## What I'd add next
- Unit tests (Django's `TestCase`) for views and model logic
- REST API endpoints (Django REST Framework) for a future mobile client
- Task categories/tags
- Email reminders for due dates
