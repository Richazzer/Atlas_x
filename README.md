# Atlas X — Django User Accounts

A Django project with a custom user model, email-based sign-in, social login and user profiles. It was my first project built with AI-assisted coding.

## Features

- **Custom user model** with profile picture, bio, date of birth, phone number, address and email-verified flag.
- **Email sign-in** with django-allauth: email is the login, verification is required, and repeated failed logins are rate-limited.
- **Social login:** Google and Apple providers configured.
- **Profiles:** registration, a profile page and profile editing.
- **Preferences:** light or dark theme and notification settings per user.

## Tech stack

| Area | Tools |
| --- | --- |
| Backend | Python, Django 5.2, django-allauth |
| Frontend | Django templates |
| Media | Pillow (profile pictures) |
| Database | SQLite |

## Run locally

Needs Python 3.10 or newer.

```bash
git clone https://github.com/Richazzer/Atlas_x.git
cd Atlas_x
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

To use Google or Apple login, replace the placeholder credentials under `SOCIALACCOUNT_PROVIDERS` in `atlas_x/settings.py` with your own (or add them as a Social application in the Django admin).

## Project structure

```
atlas_x/     project settings and URLs
users/       custom user, profile, forms and views
templates/   login, registration and profile pages
```

## Status

Learning project, built in 2025.

## Author

**Raphael Joseph (Rizz)** — AI engineer and Business Information Technology student, University of Dar es Salaam. GitHub: [@Richazzer](https://github.com/Richazzer)
