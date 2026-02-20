# ⚛️ AtomicCart: Scalable E-Commerce REST API

A production-ready, highly scalable E-Commerce backend built with **Django** and **Django Rest Framework (DRF)**. Designed with a focus on **atomic operations**, **concurrency handling**, and **high performance**.

---

## 🚀 Key Features

- **🔐 Robust Auth**: Custom User Model with JWT (SimpleJWT) authentication and Role-Based Access Control (RBAC).
- **🛒 Safe Checkout**: Atomic transactions and pessimistic locking (`select_for_update`) to prevent overselling and race conditions.
- **⚡ Performance First**: 
  - **Redis Caching** for high-traffic product listings.
  - **Optimized SQL** with `select_related` and `prefetch_related` (N+1 avoidance).
  - Database indexing on critical fields (`slug`, `name`, `category`).
- **📦 Modular Architecture**: Decoupled apps for `users`, `products`, `cart`, `orders`, and `payments`.
- **📜 Professional API Docs**: Self-documenting OpenAPI 3.0 schema with **Swagger UI** and **ReDoc**.
- **🐳 Dockerized**: Fully containerized environment using Docker and Docker Compose.
- **✨ Historic Accuracy**: Price locking at the moment of purchase (`price_at_purchase`).

---

## 🛠️ Tech Stack

- **Framework**: Django & Django REST Framework
- **Database**: PostgreSQL (Production) / SQLite (Local/Dev)
- **Cache**: Redis
- **Auth**: JWT (SimpleJWT)
- **Docs**: drf-spectacular (Swagger/OpenAPI)
- **Asynchronous Tasks**: Celery & Redis (Ready for email/notifications)
- **Containerization**: Docker & Docker Compose

---

## 🏗️ Architecture & Data Flow

### The "Atomic" Checkout Flow
1. **Pessimistic Locking**: Locks the Product row in the database.
2. **Stock Validation**: Ensures quantity is available.
3. **Transaction Context**: If the mock payment fails, the database rolls back everything automatically—no partial orders or lost money.
4. **Snapshot Tracking**: Stores the exact price paid so future price changes don't affect order history.

---

## 🚦 Getting Started

### Prerequisites
- Python 3.10+
- Docker (optional)

### Local Development (Python)
1. **Clone the Repo**:
   ```bash
   git clone https://github.com/Kanna1718/AtomicCart.git
   cd AtomicCart
   ```
2. **Setup Virtual Env**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. **Environment**:
   Update your `.env` file with your `SECRET_KEY` and DB credentials.
4. **Migrate & Run**:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

### Docker Setup
```bash
docker-compose up --build
```

---

## 📖 API Documentation

Once the server is running, visit:
- **Swagger UI**: `/api/docs/`
- **ReDoc**: `/api/redoc/`
- **Root Directory**: `/api/`

---

## 🧪 Testing

Run the comprehensive test suite:
```bash
python manage.py test --settings=config.test_settings
```

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
