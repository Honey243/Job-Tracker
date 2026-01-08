# Job Application Tracker (Django)

A Django-based web application to track job applications with authentication,
profile management, deadlines, background tasks, and REST APIs.

## Features
- User authentication (Login/Register)
- Profile management with image upload
- Add, edit, delete job applications
- Application status tracking
- Deadline indicators
- Pagination
- Background tasks using Celery
- REST APIs using Django REST Framework

## Tech Stack
- Python
- Django
- Django REST Framework
- Celery & Redis
- Bootstrap 5
- SQLite (local)

## How to Run Locally

```bash
git clone https://github.com/Honey243/job-tracker-django.git
cd job-tracker-django
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
