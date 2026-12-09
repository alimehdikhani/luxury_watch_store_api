# Luxury Watch Store API

A Django REST Framework project that implements the Luxury Watch Store exercise.
The project uses SQLite, Django Debug Toolbar, serializers for every API output,
and query optimization to avoid N+1 problems.

## Features

- **N+1 Optimization:** Uses `select_related`, `prefetch_related`, and aggregate queries.
- **Atomic Updates:** Uses `F()` expressions for click counts.
- **Modular Settings:** Separated into base, dev, and prod settings.
- **Advanced Serializers:** Separate read (nested) and write (validated) serializers.
- **English Codebase:** All source code, messages, comments, and seed data are in English.

## Requirements

- Python 3.12+
- The packages listed in `requirements.txt`

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python seed_data.py
python manage.py runserver
```

The seed script creates demo users, brands, categories, products, images,
product colors, comments, and wishlist items.

Demo users:

| Username | Password |
| --- | --- |
| `testuser1` | `Test1234!` |
| `testuser2` | `Test1234!` |

Create an admin account for the Django admin panel:

```bash
python manage.py createsuperuser
```

You can also populate the database with the management command:

```bash
python manage.py populate_db
```

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/api/products/` | List all products |
| `POST` | `/api/products/` | Create a product |
| `GET` | `/api/products/{slug}/` | Product detail and click count increment |
| `GET` | `/api/luxury-special/` | Luxury special products and average luxury price |
| `GET` | `/api/me/wishlist/` | Authenticated customer profile and wishlist |

## Data Model

- `Brand`
- `Category` with `title` and `slug`
- `Product`
- `ProductImage`
- `ProductColor` with `color` and `hex_code`
- `WishList` with `customer` and `product` and a `unique_together` constraint
- `Comment`
- `Customer` as a one-to-one profile of Django's `User`

All models include `created_at` and `updated_at` timestamps.

## Tests

```bash
python manage.py test
```

The tests cover the model requirements, endpoint responses, click count
increment, wishlist authentication and output, serializer fields, and query
counts.

## Query Optimization

- Product list uses `select_related` for brand and category.
- Product detail uses `select_related` and `prefetch_related` to load images,
  colors, and comments in a fixed number of queries.
- Luxury special products use an `aggregate` query for the average price.
- Wishlist uses `select_related` for the customer and product relations.
