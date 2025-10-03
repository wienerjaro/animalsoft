#!/usr/bin/env bash
set -e

echo "=== RSS Feeder – fully automated bootstrap ==="

# 1. tear down any leftover containers and volumes
docker compose down -v

# 2. build fresh images (ensures new code / migrations are copied)
docker compose build --no-cache

# 3. start core infrastructure first (DB + Redis)
docker compose up -d db redis
sleep 3                                    # give postgres time to accept connections

# 4. create and apply database migrations
docker compose run --rm web /app/.venv/bin/python manage.py makemigrations news
docker compose run --rm web /app/.venv/bin/python manage.py migrate

# 5. create default super-user (admin / admin) if it does not exist
docker compose run --rm web /app/.venv/bin/python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', '', 'admin')
"

# 6. seed initial RSS feeds (idempotent)
docker compose run --rm web /app/.venv/bin/python manage.py seed_feeds

# 7. start remaining services (web, celery worker, celery beat)
docker compose up -d

echo ""
echo "✔ Stack ready → http://localhost:8000/admin  (admin/admin)"
echo "  Django News feed seeded – click „Pull feeds now“ or wait for beat."