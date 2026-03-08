# Tuk-Tuk Ride Hailing Platform (MVP)

Production-oriented full-stack MVP for small-city Tuk-Tuk operations.

## Stack
- Frontend: React (hooks), React Router, Axios, modern CSS architecture
- Backend: FastAPI, SQLAlchemy, JWT auth, role-based authorization
- Database: PostgreSQL
- Deployment targets: Vercel (frontend), Render (backend)

## Roles
- `customer`: browse promotions/pricing, request rides, view ride history/profile
- `driver`: view incoming rides, accept/complete rides, track history/earnings
- `admin`: manage drivers/users/rides, promotions, pricing, and platform stats

## Project Layout

```text
backend/
  app/
    api/v1/endpoints/    # Auth, users, drivers, rides, promotions, pricing, admin
    core/                # Settings, security, deps, rate limiter
    db/                  # DB session and seed logic
    models/              # SQLAlchemy models
    schemas/             # Pydantic schemas
    services/            # Driver assignment + analytics logic
    main.py
  migrations/            # Alembic migration files
  Dockerfile
  render.yaml
  requirements.txt

frontend/
  src/
    components/
    pages/
    services/
    context/
    hooks/
    layouts/
    routes/
    styles/
  vercel.json
```

## Backend Setup

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

API docs:
- `http://localhost:8000/docs`

Default seeded admin:
- Email: `admin@tuktuk.app`
- Password: `Admin12345`

## Frontend Setup

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

## API Coverage

Implemented endpoints:
- `POST /auth/register`
- `POST /auth/login`
- `POST /auth/refresh`
- `GET /auth/me`
- `GET /users`
- `GET /users/{id}`
- `DELETE /users/{id}`
- `GET /drivers`
- `POST /drivers`
- `PATCH /drivers/{id}`
- `GET /drivers/{id}/rides`
- `POST /rides/request`
- `GET /rides`
- `GET /rides/{id}`
- `PATCH /rides/{id}/accept`
- `PATCH /rides/{id}/complete`
- `PATCH /rides/{id}/cancel`
- `GET /promotions`
- `POST /promotions`
- `PATCH /promotions/{id}`
- `DELETE /promotions/{id}`
- `GET /pricing`
- `POST /pricing`
- `PATCH /pricing/{id}`
- `GET /admin/stats`
- `GET /admin/rides`
- `GET /admin/drivers`

## Deployment Notes
- Backend Render blueprint: `backend/render.yaml`
- Frontend Vercel SPA routing: `frontend/vercel.json`
- Ensure `CORS_ORIGINS` includes your Vercel URL
- Set `VITE_API_URL` in Vercel to the backend API URL (`.../api/v1`)
# toluMobile
