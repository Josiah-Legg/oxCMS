# oxCMS

A small, Wagtail-inspired Django CMS with flat pages + markdown posts,
a media library, role-based auth, and SQLite or PostgreSQL support.

## Quick start (local)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit `http://localhost:8000/` and `http://localhost:8000/admin/`.

## Docker (VPS)

```bash
docker compose up --build
```

The `web` service runs migrations on start and serves with gunicorn on
port 8000 backed by Postgres. Uploaded media is persisted in the
`media_data` named volume.

## Roles

Running `migrate` seeds three groups via a `post_migrate` signal:

- **Admin** — full access to pages, posts, media, and users.
- **Editor** — full access to pages, posts, and media.
- **Author** — can create/edit their own posts and upload media.

Assign users to groups from the Django admin under **Users**.

## Switching databases

Edit `DATABASE_URL` in `.env`:

- SQLite: `sqlite:///db.sqlite3`
- Postgres: `postgres://user:pass@host:5432/dbname`
