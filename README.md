# Job Portal Management System

A beginner-friendly job portal built with Python, Django, SQLite, HTML and CSS.

## Features
- Register and log in as a **Job Seeker** or **Recruiter**
- Recruiters can create, edit and delete their own job postings
- Everyone can browse and search active jobs
- Job seekers can apply once per job and include a cover message
- Job seekers can view their applications and current status
- Recruiters can view applicants and update application status
- Django admin site for administration

## Requirements
- Python 3.10 or newer
- pip

## Setup and run (Windows)

Open Command Prompt or PowerShell in this project folder.

```bash
py -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

For macOS/Linux, activate the virtual environment with:
```bash
source venv/bin/activate
```
Then run the same `pip install`, migration, superuser and runserver commands.

## First use
1. Open the site and choose **Register**.
2. Create a Job Seeker account to browse and apply for jobs.
3. Create a separate Recruiter account to post jobs and manage applicants.
4. The admin site is at http://127.0.0.1:8000/admin/.

## Project structure

```text
job_portal_management_system/
├── manage.py
├── requirements.txt
├── README.md
├── jobportal/                 # Project configuration and URL routing
├── accounts/                  # Custom user model, registration and profiles
├── jobs/                      # Job posting and search
├── applications/              # Job applications and status updates
├── templates/                 # Shared HTML templates
└── static/css/                # Stylesheet
```

## Important notes
- This is an educational starter project, not a production deployment.
- Before production use, configure environment-based secrets, HTTPS, email verification,
  password reset, file upload validation, logging, backups and deployment settings.
- SQLite is used by default so the project runs without installing a separate database.
