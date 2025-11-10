#!/bin/bash
# Railway release script - migrations və digər deployment addımları
set -e

echo "Running migrations..."
python manage.py migrate --noinput

echo "Collecting static files..."
python manage.py collectstatic --noinput

echo "Release complete!"

