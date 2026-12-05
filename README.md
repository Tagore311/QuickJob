# QuickJob – Django Job Portal

QuickJob is a beginner-friendly Django job portal project. It includes job browsing, keyword/location/category search, job details, account registration and login, profile editing, job applications, application tracking, and Django Admin.

## Features

- Home page with latest jobs
- Browse and filter jobs by keyword, location, and category
- Job detail page
- User registration, login, logout, and profile editing
- Apply for a job once per account
- Track application status
- Admin management for jobs, companies, categories, and applications
- MySQL support for the existing QuickJob database
- Safe demo-data command for a fresh/empty database

## Project structure

```text
QuickJob_Full_Source/
├── backend/
│   ├── accounts/
│   │   ├── migrations/
│   │   ├── templates/accounts/
│   │   ├── forms.py, views.py, urls.py, admin.py, tests.py
│   ├── jobs/
│   │   ├── management/commands/load_demo_data.py
│   │   ├── migrations/
│   │   ├── templates/jobs/
│   │   ├── models.py, views.py, urls.py, admin.py, tests.py
│   ├── quickjob/
│   ├── static/css/style.css
│   ├── .env.example
│   ├── manage.py
│   └── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3.12
- MySQL Server (for the existing database setup)
- MySQL Workbench (optional GUI)

## Setup on Windows PowerShell

1. Extract this folder. Open PowerShell in `QuickJob_Full_Sourceackend`.
2. Create and activate a virtual environment:

   ```powershell
   py -3.12 -m venv venv
   .env\Scripts\Activate.ps1
   ```

3. Install packages:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Copy the environment template and edit your local values:

   ```powershell
   Copy-Item .env.example .env
   ```

   Open `.env` and set your MySQL password. Do not share or upload `.env`.

5. Make sure MySQL is running and the database name in `.env` exists. The default is `jobfinder_db`, matching the original QuickJob setup.
6. Apply migrations:

   ```powershell
   python manage.py migrate
   ```

   Existing `jobs`, `company`, and `category` tables are preserved when they already exist. On a completely new database, the included migration creates those tables. Django also creates its authentication/session tables and the `JobApplication` table.

7. If the job/company/category tables are empty and you want demonstration records, run:

   ```powershell
   python manage.py load_demo_data
   ```

   This command only inserts demo records when the relevant tables are empty. It does not delete or replace existing records.

8. Create an administrator and start the website:

   ```powershell
   python manage.py createsuperuser
   python manage.py runserver
   ```

9. Open `http://127.0.0.1:8000/`.

## Main URLs

| URL | Purpose |
|---|---|
| `/` | Home page |
| `/jobs/` | Browse and search jobs |
| `/jobs/1/` | Job detail (replace 1 with a real job ID) |
| `/register/` | Create an account |
| `/login/` | Login |
| `/logout/` | Logout (POST request) |
| `/profile/` | Edit profile (login required) |
| `/my-applications/` | Track applications (login required) |
| `/admin/` | Django administration |

## Existing database compatibility

The `Job`, `Company`, and `Category` models map to the original MySQL tables (`jobs`, `company`, and `category`). They use `managed = False` so Django does not alter or delete those tables through normal model migrations. A one-time compatibility migration creates any of these three tables only if they are missing. If a table already exists, it is left untouched.

The application-tracking table is new and managed by Django. It stores the signed-in user, the job ID, the application date, and the status. It does not alter the existing jobs table.

Expected legacy columns:

- `company`: `company_id`, `company_name`, `company_email`, `company_location`, `company_website`
- `category`: `category_id`, `category_name`
- `jobs`: `job_id`, `job_title`, `job_description`, `job_salary`, `job_location`, `company_id`, `category_id`

If your actual MySQL columns differ, do not run migrations blindly; compare your table structure first.

## Security notes

- Never commit `.env`, database passwords, secret keys, local database dumps, or personal data.
- The development secret-key fallback is only for local learning. Set a private `DJANGO_SECRET_KEY` in `.env` for real use.
- Before deployment, set `DJANGO_DEBUG=False` and configure `DJANGO_ALLOWED_HOSTS`.
- GitHub stores your source code; it does not automatically host/run the Django website.
