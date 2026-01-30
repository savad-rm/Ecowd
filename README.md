# Ecowd E-Commerce Backend

A production-grade FastAPI backend for an e-commerce platform.

## Features

- **FastAPI** high-performance web framework.
- **SQLAlchemy 2.0** ORM with **Alembic** migrations.
- **OAuth2 Authentication** with JWT (Access + Refresh Tokens).
- **OTP & Password** Login support.
- **Role-based Access Control** (Superadmin vs User).
- **MySQL & SQLite** support.
- **Docker** ready.

## Folder Structure

```
app/
├── core/           # Config, Security, Deps
├── db/             # Database session & Base
├── models/         # SQLAlchemy Models
├── schemas/        # Pydantic Schemas
├── crud/           # Database CRUD Operations
├── routers/        # API Endpoints
├── services/       # Business Logic (OTP)
└── main.py         # App Entry Point
alembic/            # Migrations
tests/              # Tests (Placeholder)
```

## Local Setup

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd Ecowd
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   # Windows:
   .\venv\Scripts\activate
   # Linux/Mac:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**
   Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
   Update `DATABASE_URL` and `SECRET_KEY`.

5. **Migrations**
   Initialize DB with Alembic:
   ```bash
   alembic upgrade head
   ```

6. **Run Server**
   ```bash
   uvicorn app.main:app --reload
   ```

   The API will be available at `http://localhost:8000`.

## Docker Setup

1. **Build Image**
   ```bash
   docker build -t ecowd-backend .
   ```

2. **Run Container**
   ```bash
   docker run -d -p 8000:8000 --env-file .env ecowd-backend
   ```

## API Documentation

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## Deployment Notes (Render/Cloud)

- **Database**: Ensure `DATABASE_URL` is set to your production database.
- **Secret Key**: Set a strong `SECRET_KEY`.
- **CORS**: Update `allow_origins` in `app/main.py` for your frontend domain.

## VS Code Port Forwarding

If developing in VS Code (remote/codespaces):
- Go to "Ports" view.
- Forward port `8000`.
- Access via the provided localhost link.
