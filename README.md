# CoreDeskAPI

CoreDeskAPI is a FastAPI-based backend service designed for dashboards, CRM systems, and letter/document management.

## Features
- JWT Authentication & Role Management
- CRM APIs (Leads, Clients, Notes)
- Dashboard Metrics APIs
- Letter Template & Generation APIs
- Activity & Audit Logs

## Tech Stack
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- JWT Authentication

## Run Locally
```bash
uvicorn app.main:app --reload
