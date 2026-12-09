# Luxury Watch Store API

A high-performance Django REST Framework API.

## Features
* **N+1 Optimization:** Uses `select_related` and `prefetch_related`.
* **Atomic Updates:** Uses `F()` expressions for click counts.
* **Modular Settings:** Separated into base, dev, and prod.
* **Advanced Serializers:** Separate GET (nested) and POST (validated) serializers.

## Quick Setup

1. Install dependencies:
   `pip install django djangorestframework django-environ django-debug-toolbar Pillow`

2. Run migrations:
   `python manage.py migrate`

3. Seed database (generates products and images):
   `python seed_data.py`

4. Start server:
   `python manage.py runserver`

## Endpoints
* `/api/products/` (GET, POST)
* `/api/products/<slug>/` (GET)
* `/api/luxury-special/` (GET)
* `/api/me/wishlist/` (GET)
