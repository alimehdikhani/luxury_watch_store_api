# Luxury Watch Store API

A high-performance Django REST Framework API for a luxury watch store, built with a focus on database optimization and clean architecture.

## 🚀 Key Features
*   **N+1 Query Optimization:** Utilized `select_related`, `prefetch_related`, and `annotate/aggregate` to minimize database hits and maximize performance.
*   **Atomic Increment:** Used `F()` expressions for safely incrementing `click_count` without race conditions.
*   **Modular Settings:** Segregated settings into `base`, `dev`, and `prod` for secure and scalable deployments.
*   **Advanced Serializers:** Separate GET (nested relationships) and POST (validation) serializers.
*   **Automated Seeding:** Included a `seed_data.py` script to populate the database with realistic English data and images.

## 🛠️ Tech Stack
*   Python 3
*   Django & Django REST Framework
*   SQLite (Development) / PostgreSQL (Production ready)
*   Django Debug Toolbar

## ⚙️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/alimehdikhani/luxury_watch_store_api.git
   cd luxury_watch_store_api
