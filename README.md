# Online Job Portal for Freshers

A comprehensive job portal platform designed specifically for fresh graduates to discover entry-level opportunities, build their profiles, and connect with employers.

## Features

- **Job Listings**: Browse and filter entry-level job opportunities
- **User Profiles**: Create and manage professional profiles
- **Applications**: Apply to jobs and track application status
- **Employer Dashboard**: Post jobs and manage applications
- **Notifications**: Real-time job alerts and updates
- **Ratings & Reviews**: Company reviews and ratings from employees
- **Resume Upload**: Upload and manage resumes
- **Saved Jobs**: Bookmark favorite job listings
- **Application Tracking**: Track all your job applications

## Tech Stack

- **Backend**: Django
- **Frontend**: HTML, TailwindCSS, JavaScript
- **Database**: SQLite (Development) / PostgreSQL (Production)
- **Authentication**: Django Authentication System

## Project Structure

```
OnlineJobPortal/
├── backend/
│   ├── jobportal_project/        # Django project settings
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── apps/
│   │   ├── users/               # User management
│   │   ├── jobs/                # Job postings and management
│   │   ├── applications/        # Job applications
│   │   ├── companies/           # Company profiles
│   │   ├── notifications/       # Notifications system
│   │   └── reviews/             # Company reviews
│   ├── templates/               # HTML templates
│   ├── static/                  # CSS, JS, images
│   ├── manage.py
│   ├── requirements.txt
│   └── README.md
├── frontend/                     # Frontend files
│   ├── package.json
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── public/
│   └── src/
├── SETUP.md
└── README.md
```

## Setup Instructions

See [SETUP.md](SETUP.md) for detailed setup and installation instructions.

## Getting Started

1. Clone the repository
2. Follow the setup instructions in SETUP.md
3. Run migrations
4. Start the development server

## License

MIT License
