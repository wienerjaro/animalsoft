# RSS Feeder

Curate internal article digests from RSS sources.

## Stack
- Python 3.12
- Django 5.x
- PostgreSQL
- Redis
- Celery
- Poetry
- Docker & Docker Compose

## Quick Start
```bash
# clone repo
git clone &lt;url&gt; && cd rss_feeder

# env
cp .env.example .env

# run
docker compose up -d --build

# migrate & user
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```

Visit http://localhost:8000/admin and add RSS sources.

## Management
```bash
# fetch articles manually
docker compose exec web python manage.py fetch_articles

# run worker / beat locally
poetry install
poetry run celery -A rss_feeder worker -l info
poetry run celery -A rss_feeder beat -l info
```

## Testing & Quality
```bash
poetry run pre-commit run --all
poetry run pytest
```

## License
MIT – see LICENSE file.
