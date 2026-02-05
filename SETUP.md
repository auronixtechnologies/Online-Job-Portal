# Online Job Portal - Setup Guide

## Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Node.js 14+ (for frontend build tools)
- Virtual environment (venv or conda)

## Backend Setup

### 1. Create Virtual Environment

```bash
cd backend
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment Configuration

Create a `.env` file in the backend directory:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 4. Database Migration

```bash
python manage.py migrate
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser

```bash
python manage.py createsuperuser
```

### 6. Run Development Server

```bash
python manage.py runserver
```

Server will be available at `http://localhost:8000`

## Frontend Setup

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Build TailwindCSS

```bash
npm run build:css
```

### 3. Development Server

```bash
npm run dev
```

## Project Features to Implement

- [ ] User authentication and registration
- [ ] Job listing and filtering
- [ ] User profile management
- [ ] Job applications system
- [ ] Employer dashboard
- [ ] Company profiles
- [ ] Resume upload functionality
- [ ] Job alerts and notifications
- [ ] Saved jobs feature
- [ ] Company reviews and ratings
- [ ] Search and advanced filtering

## Admin Interface

Access Django admin at: `http://localhost:8000/admin`

## API Documentation

API endpoints will be documented using Django REST Framework (if used).

## Troubleshooting

### Port Already in Use

If port 8000 is already in use:
```bash
python manage.py runserver 8001
```

### Database Errors

Reset database and migrations:
```bash
python manage.py flush
python manage.py migrate
```

## Additional Notes

- Static files are served during development automatically
- For production, run: `python manage.py collectstatic`
- Use SQLite for development, consider PostgreSQL for production

## Next Steps

1. Start the development server
2. Create Django apps for each feature
3. Define models in each app
4. Create views and URLs
5. Build templates with TailwindCSS
6. Implement authentication system
