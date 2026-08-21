# JobPortal

This is a Django-based Job Portal project scaffold with apps: `accounts`, `jobs`, and `applications`.

Features:
- Job seeker and recruiter profiles
- Job posting and applications
- Resume upload
- MySQL configuration via environment variables

Setup (Windows):

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create MySQL database and configure `.env` with DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DJANGO_SECRET_KEY

Run migrations:

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
