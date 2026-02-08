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

## Setup Instructions

1. Clone the repo:

```bash
git clone https://github.com/YOUR_USERNAME/CoreDeskAPI.git
```
```bash
cd CoreDeskAPI
```

2. Create a virtual environment and activate it:
```bash
python -m venv venv  
source venv/bin/activate  # Linux/Mac  
venv\Scripts\activate     # Windows
```
3. Install dependencies:
```bash
pip install -r requirements.txt
```
4. Create `.env` in the project root with your database credentials:
```bash
DATABASE_URL=postgresql://username:password@localhost:5432/coredesk_db
```

### First Migration
1. Alembic migration generate koro:
```bash
alembic revision --autogenerate -m "Your message"
```
2. Apply migration to database:
```bash
alembic upgrade head
```
5. Run the app:
```bash
uvicorn app.main:app --reload
```
6. Visit API docs:
```bash
http://127.0.0.1:8000/docs
```