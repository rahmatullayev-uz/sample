#!/bin/sh
set -e

uv run --no-dev python manage.py migrate --noinput
if [ -d "/app/locale" ]; then
    uv run --no-dev python manage.py compilemessages || true
fi
uv run --no-dev python manage.py collectstatic --noinput

exec "$@"
