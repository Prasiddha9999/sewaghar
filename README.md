# SewaGhar

Home-services marketplace for Nepal, built with Django. Homeowners request a service (electrician, plumber, cleaner and so on), professionals accept and complete the job, and payment can go through Khalti. Sign-up OTPs are sent by email. The admin uses a vendored copy of the `jazzmin` theme (in `jazzmin/`, not installed from PyPI).

Live: https://sewaghar.regmicode.com

## Requirements

- Python 3.11 (the server runs 3.11)
- PostgreSQL for a production-like setup, or SQLite for quick local work (no install needed)

Work from `main`. The old `master` branch is no longer the default.

## Local setup

1. Clone and enter the repo:
   ```bash
   git clone https://github.com/Prasiddha9999/sewaghar.git
   cd sewaghar
   ```
2. Create a virtual environment and install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Create your `.env` and fill it in:
   ```bash
   cp .env.example .env
   ```
   Set `DJANGO_SECRET_KEY`. For SQLite, set `DJANGO_DB_ENGINE=sqlite`. Any other value uses PostgreSQL with the `DJANGO_DB_*` settings. Uncomment an optional variable only when you give it a value: an empty value overrides the default in `settings.py`.
4. Create the database and an admin user:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
5. Run the server:
   ```bash
   python manage.py runserver
   ```
   Open http://127.0.0.1:8000 and the admin at http://127.0.0.1:8000/admin/.

OTP emails need `DJANGO_EMAIL_HOST_PASSWORD` (a Gmail app password for the sending account). Khalti payment verification uses a key set in `khaltiapp/views.py`, not an environment variable.

## Environment variables

| Name | Required | Purpose |
|---|---|---|
| `DJANGO_SECRET_KEY` | Required | Django secret key. Startup fails without it. |
| `DJANGO_DEBUG` | Optional | `1`, `true`, `yes` or `on` turns debug on. Defaults to on when unset, so set it to `0` on a server. |
| `DJANGO_ALLOWED_HOSTS` | Optional | Comma-separated hosts. Defaults to the production domains plus `localhost` and `127.0.0.1`. |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Optional | Comma-separated origins. Defaults to the production domains. |
| `DJANGO_DB_ENGINE` | Optional | `sqlite` uses `db.sqlite3`. Anything else uses PostgreSQL. |
| `DJANGO_DB_NAME` | Optional | PostgreSQL database name. Default `sewaghar`. |
| `DJANGO_DB_USER` | Optional | PostgreSQL user. Default `postgres`. |
| `DJANGO_DB_PASSWORD` | Optional | PostgreSQL password. Set it rather than relying on the default in `settings.py`. |
| `DJANGO_DB_HOST` | Optional | PostgreSQL host. Default `localhost`. |
| `DJANGO_DB_PORT` | Optional | PostgreSQL port. Empty means the driver default (5432). |
| `DJANGO_TIME_ZONE` | Optional | Django time zone. Default `UTC`. |
| `DJANGO_EMAIL_HOST` | Optional | SMTP host. Default `smtp.gmail.com`. |
| `DJANGO_EMAIL_PORT` | Optional | SMTP port. Default `587`. |
| `DJANGO_EMAIL_HOST_USER` | Optional | Sending address. Defaults to the project Gmail account. |
| `DJANGO_EMAIL_HOST_PASSWORD` | Required for email | Gmail app password for the sending account. Without it OTP emails fail. |
| `DJANGO_EMAIL_USE_TLS` | Optional | Use TLS for SMTP. Default on. |
| `DJANGO_COOKIE_SECURE` | Optional | Secure session and CSRF cookies when debug is off. Default on. |
| `DJANGO_SSL_REDIRECT` | Optional | Redirect HTTP to HTTPS when debug is off. Default off. |

## Deploy

Open a PR into `main`. To release, merge `main` → `production` with a merge commit. GitHub Actions deploys to the cPanel server automatically. Secrets live only in the server's `.env` and are never committed.

## Contributing

Fork the repo, create a branch, and open a PR into `main`. Only the owner merges.
