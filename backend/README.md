# Online Job Portal - Django Backend

A comprehensive Django REST API for an online job portal platform designed for fresh graduates.

## Features

- User authentication and profile management
- Job listings and search functionality
- Job applications tracking
- Company profiles and verification
- Review and rating system
- Notification system
- Job alerts

## Project Structure

```
backend/
├── jobportal_project/        # Django project settings
├── apps/
│   ├── users/               # User management
│   ├── jobs/                # Job postings
│   ├── applications/        # Job applications
│   ├── companies/           # Company profiles
│   ├── notifications/       # Notifications
│   └── reviews/             # Reviews system
├── templates/               # HTML templates
├── static/                  # CSS and JS files
├── manage.py                # Django management
└── requirements.txt         # Python dependencies
```

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser

```bash
python manage.py createsuperuser
```

### 4. Run Development Server

```bash
python manage.py runserver
```

Server will be available at `http://localhost:8000`

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login
- `GET /api/auth/profile/` - Get current user profile

### Jobs
- `GET /api/jobs/` - List jobs
- `GET /api/jobs/<id>/` - Get job details
- `POST /api/jobs/` - Create job (employer only)
- `GET /api/jobs/saved/` - Get saved jobs
- `POST /api/jobs/<id>/save/` - Save/Unsave job

### Applications
- `GET /api/applications/` - List applications
- `POST /api/applications/job/<job_id>/apply/` - Apply for job

### Companies
- `GET /api/companies/` - List companies
- `GET /api/companies/<id>/` - Get company details
- `GET /api/companies/profile/` - Get current company profile

### Reviews
- `GET /api/reviews/company/<company_id>/` - Get company reviews
- `POST /api/reviews/company/<company_id>/create/` - Create review

### Notifications
- `GET /api/notifications/` - Get notifications
- `POST /api/notifications/<id>/read/` - Mark as read
- `GET /api/notifications/alerts/` - Get job alerts

## Environment Variables

Create `.env` file in backend directory:

```env
DEBUG=True
SECRET_KEY=your-secret-key
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost,127.0.0.1
```

## Admin Panel

Access Django admin at: `http://localhost:8000/admin`

## Technologies Used

- Django 4.2.7
- Django REST Framework
- SQLite (Development)
- Python 3.9+
