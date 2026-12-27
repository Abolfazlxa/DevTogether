# DevTogether
<<<<<<< HEAD

A Django website for the DevTogether development team, featuring member profiles, a project portfolio, and a support ticket system with live chat.

## Features

- User registration, login, and dashboard
- Profile and public page for each developer
- Skill and portfolio management
- Support tickets with categories and priorities
- Real-time ticket chat over WebSocket
- Jalali (Persian) dates

## Tech Stack

Django 6.1, Django Channels, Daphne, Django REST Framework, SQLite, Pillow, and jdatetime

## Getting Started

Requires Python 3.12 or later. Run these commands in the folder that contains `manage.py`.

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The site runs at `http://127.0.0.1:8000`, and the admin panel at `http://127.0.0.1:8000/admin/`.

For local development, set `DEBUG = True` in `Devtogether/settings.py` so uploaded images are served.

## Adding a Developer

1. Create the user and enable **Staff status** in the admin panel.
2. Create a **Developer profile** for that user.
3. The user can then open the developer dashboard at `/auth/developer/`.

## Main Routes

| Route | Description |
|---|---|
| `/` | Home page |
| `/auth/register/` | Sign up |
| `/auth/login/` | Log in |
| `/auth/panel/` | User dashboard |
| `/auth/developer/` | Developer dashboard |
| `/portfolio/developer/<slug>/` | Developer page |
| `/portfolio/project/<id>/` | Project page |
| `/ticket/view/<id>` | Ticket chat (user) |
| `/ticket/admin/view/<id>` | Ticket chat (staff) |
| `ws/tickets/<id>/` | WebSocket endpoint |

## Project Structure

```
Devtogether/   Settings, URLs, and ASGI config
core/          Home and 404 pages
account/       Users, developers, and skills
portfolio/     Projects
ticket/        Tickets and live chat
media/         Uploaded files
```

## Deployment Notes

- Keep `DEBUG = False`.
- Load `SECRET_KEY` from an environment variable and keep it out of the repository.
- Restrict `ALLOWED_HOSTS` to your domain.
- `InMemoryChannelLayer` only works with a single process. Use Redis (`channels_redis`) for multiple processes.
- Serve `media` files through your web server.
=======
A collaborative developer portfolio platform built with Django.
>>>>>>> 2587444f9f10b32253091b233e29bd0cb06f728b
