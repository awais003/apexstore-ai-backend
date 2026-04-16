# ApexStore AI: Django Backend

This is the core administrative and transactional layer of the ApexStore AI ecosystem. It manages the product catalog, user authentication, and coordinates tasks with the AI layer.

## ⚙️ Core Responsibilities

- **API Engine:** Provides endpoints for the React frontend.
- **Data Modeling:** Manages the relational schema for products, orders, and users.
- **Task Orchestration:** Integrates with Celery/Redis for background AI processing.

## 🛠 Tech Stack

- **Framework:** Django & Django REST Framework (DRF)
- **Database:** [Your Database, e.g., PostgreSQL]
- **Language:** Python 3.x

## 🚀 Quick Start

1. Clone the repo.
2. Create a `.env` file based on `.env.example`.
3. Run `python manage.py migrate`.
4. Run `python manage.py runserver`.
