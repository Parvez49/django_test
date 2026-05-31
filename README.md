# Django Test

Django Test is a learning project built with Django and a custom user model. It currently covers user account CRUD, avatar upload, Django admin, pagination, template rendering, and form handling.

This README is written as a practical guide for two goals:

1. Run the project locally for learning.
2. Prepare and deploy the project using a production-grade approach.

## Current Scope

Implemented so far:

1. Custom user model in the `accounts` app
2. User list, detail, create, update, and delete flows
3. Avatar upload support
4. Django messages framework for success feedback
5. Server-side pagination on the user list
6. Tailwind CDN-based UI for the tutorial stage
7. Django admin support

Current URLs:

1. `/` redirects to `/users/`
2. `/users/` shows the paginated user list
3. `/users/create/` creates a user
4. `/users/<id>/` shows a user profile
5. `/users/<id>/edit/` updates a user
6. `/users/<id>/delete/` deletes a user
7. `/admin/` is the Django admin panel

## Tech Stack

1. Django 4.2
2. SQLite for the current local database
3. Pillow for image uploads
4. python-decouple for environment variable loading
5. Tailwind CSS via CDN for the current UI layer

## Project Structure

```text
django_test/
├── accounts/
│   ├── migrations/
│   ├── templates/accounts/
│   ├── admin.py
│   ├── forms.py
│   ├── managers.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── django_test/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── media/
├── static/
├── templates/
│   └── base.html
├── db.sqlite3
├── manage.py
├── README.md
└── requirements.txt
```

## Local Development Setup

### 1. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create your environment file

If you use a `.env` file, define at least:

```env
SECRET_KEY=change-this-in-development-too
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

### 4. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create an admin user

```bash
python manage.py createsuperuser
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Useful Commands

```bash
python manage.py runserver
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py check
python manage.py test
python manage.py collectstatic
```

## How the Current App Works

High-level request flow:

1. Browser requests a URL.
2. Django matches it through `django_test/urls.py` and `accounts/urls.py`.
3. A view in `accounts/views.py` handles the request.
4. Forms in `accounts/forms.py` validate incoming POST data.
5. Models in `accounts/models.py` read or write data.
6. Django renders a template and returns the response.

For create/update form submission:

1. `GET /users/create/` renders the empty form.
2. Submitting the form sends a `POST` request to the same URL.
3. The view binds `request.POST` and `request.FILES` to `UserCreateForm`.
4. `form.is_valid()` runs validation.
5. If valid, `form.save()` creates the user.
6. Django adds a success message.
7. Django redirects to the user detail page.

## Production Deployment Guideline

This project can be deployed now for learning, but the current repository is still in tutorial mode. For real production, do not deploy exactly as-is without hardening the configuration.

### Recommended Standard Architecture

For a serious Django deployment, use this baseline architecture:

1. Django app served by Gunicorn
2. Nginx as reverse proxy
3. PostgreSQL instead of SQLite
4. Environment variables for secrets and host configuration
5. Static files served efficiently through Nginx or object storage/CDN
6. Media files stored outside the application container or server disk if you plan to scale
7. HTTPS enabled at the proxy or load balancer
8. Process supervision via `systemd`, Docker, or your platform runtime

For large-scale growth later, extend with:

1. Redis
2. Celery for background jobs
3. S3-compatible object storage for media
4. CDN for static/media delivery
5. Centralized logging and monitoring
6. Horizontal scaling behind a load balancer

## Before First Production Deploy

### Settings that must be production-safe

Before production, your Django settings should be updated to support:

1. `DEBUG=False`
2. A strong `SECRET_KEY` from environment variables only
3. Correct `ALLOWED_HOSTS`
4. `CSRF_TRUSTED_ORIGINS` for your domain
5. Secure cookie settings
6. HTTPS / SSL redirect settings
7. Production static file handling
8. Production media file strategy
9. Production database configuration

### Replace SQLite in production

SQLite is acceptable for local learning, but not for a serious deployed multi-user app. For deployment, use PostgreSQL.

Why:

1. Better concurrency
2. Better reliability under load
3. Better backup and operational tooling
4. Standard production choice for Django

### Do not rely on Tailwind CDN forever

Tailwind CDN is fine for tutorial and prototype stages. For production, the standard approach is to build Tailwind ahead of time and serve compiled static assets.

Why:

1. Better performance
2. Smaller CSS output
3. More predictable builds
4. Better CSP compatibility

## Recommended Environment Variables

At minimum, define these in production:

```env
SECRET_KEY=replace-with-a-long-random-secret
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgres://user:password@host:5432/dbname
CSRF_TRUSTED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

If you later add object storage and cache:

```env
REDIS_URL=redis://127.0.0.1:6379/0
AWS_ACCESS_KEY_ID=...
AWS_SECRET_ACCESS_KEY=...
AWS_STORAGE_BUCKET_NAME=...
AWS_S3_REGION_NAME=...
```

## Recommended Production Dependencies

These are not added yet in this repository, but they are typical for production deployment:

```bash
pip install gunicorn psycopg[binary]
```

Common additions depending on your approach:

1. `whitenoise` for static files in simpler deployments
2. `django-environ` or continue with `python-decouple`
3. `sentry-sdk` for error monitoring
4. `celery` and `redis` for background jobs
5. `boto3` and `django-storages` for S3 media/static storage

## First Deployment Options

There are two reasonable ways to deploy this project first.

### Option A: VPS Deployment

Best for learning how production works internally.

Recommended stack:

1. Ubuntu server
2. Python virtual environment
3. PostgreSQL
4. Gunicorn
5. Nginx
6. systemd

High-level flow:

1. Provision a Linux server.
2. Install Python, PostgreSQL, Nginx, and build tools.
3. Clone the repository onto the server.
4. Create a virtual environment.
5. Install requirements plus production packages.
6. Set environment variables.
7. Run migrations.
8. Run `collectstatic`.
9. Start Gunicorn.
10. Configure Nginx to proxy to Gunicorn.
11. Add HTTPS with Let's Encrypt.
12. Create a `systemd` service for Gunicorn.

Typical commands:

```bash
sudo apt update
sudo apt install python3-venv python3-pip nginx postgresql postgresql-contrib

git clone <your-repo-url>
cd django_test

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn psycopg[binary]

python manage.py migrate
python manage.py collectstatic
python manage.py createsuperuser

gunicorn django_test.wsgi:application --bind 127.0.0.1:8000
```

This is only the base flow. You still need proper production settings and service files.

### Option B: Platform-as-a-Service

Best for the fastest first deployment.

Good examples:

1. Render
2. Railway
3. Fly.io
4. PythonAnywhere for smaller learning deployments

Typical platform flow:

1. Push code to GitHub.
2. Create a new web service.
3. Add environment variables.
4. Attach a PostgreSQL database.
5. Set build command.
6. Set start command.
7. Run migrations during deploy.
8. Configure domain and HTTPS.

Typical commands for the platform:

```bash
pip install -r requirements.txt && pip install gunicorn psycopg[binary]
python manage.py migrate && python manage.py collectstatic --noinput
gunicorn django_test.wsgi:application
```

For a first public deployment, this is usually the easiest route.

## Production Readiness Checklist

Use this checklist before announcing the app publicly.

### Security

1. `DEBUG=False`
2. Real secret key stored outside the repo
3. `ALLOWED_HOSTS` set correctly
4. `CSRF_TRUSTED_ORIGINS` set correctly
5. HTTPS enabled
6. Admin URL protected and superuser credentials strong
7. Dependency versions reviewed and pinned

### Database

1. PostgreSQL configured
2. Automated backups enabled
3. Restore process tested

### Static and Media

1. `collectstatic` runs successfully
2. Media upload path works in production
3. Do not depend on local disk for media if you expect multiple app instances

### Operations

1. Error logging enabled
2. Application logs available
3. Health checks defined
4. Restart strategy defined
5. Monitoring and alerts configured

### Quality

1. Run `python manage.py check`
2. Add tests for user CRUD flows
3. Test avatar upload in production-like conditions
4. Test pagination and admin login after deployment

## Standard Large-Scale Evolution Path

If this learning project grows into a more serious application, the usual sequence is:

1. Move from SQLite to PostgreSQL
2. Build Tailwind assets instead of using CDN
3. Move media files to S3-compatible object storage
4. Add Redis and background jobs
5. Split settings into development and production modules
6. Add Docker and CI/CD pipelines
7. Add structured logging, tracing, and metrics
8. Add automated tests before every deployment

## Suggested First Deployment Plan For This Repository

Because this project is still early-stage but already usable, the most practical path is:

1. Deploy first on Render or Railway for speed
2. Use PostgreSQL from day one
3. Keep media handling simple initially, but plan object storage next
4. After the first successful deploy, move to compiled Tailwind and stronger static/media strategy
5. Add tests before the second major release

## Notes About This Repository Today

Important current realities:

1. The project currently uses SQLite locally.
2. The current UI uses Tailwind through CDN.
3. Media uploads are stored locally in the `media/` directory.
4. The root URL redirects to `/users/`.
5. The app is suitable for learning and a first controlled deployment, but not yet hardened for high-scale production without the configuration changes described above.

## Next Recommended Work After Deployment

1. Production settings hardening
2. PostgreSQL migration
3. Static/media production strategy
4. Automated tests for the accounts app
5. CI/CD pipeline setup
6. Monitoring and error tracking
