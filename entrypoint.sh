#!/bin/sh
set -e

python manage.py migrate --noinput
python manage.py collectstatic --noinput > /dev/null
# Loads resume data only if the database is empty (safe on every start)
python manage.py seed_resume

if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
  python manage.py createsuperuser --noinput \
    --email "${DJANGO_SUPERUSER_EMAIL:-admin@example.com}" 2>/dev/null || true
fi

exec "$@"
