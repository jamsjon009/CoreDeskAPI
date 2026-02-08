from fastapi import FastAPI
from app.endpoint import user
from app.database import engine, Base

# Create tables (optional if Alembic already migrated)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="CoreDeskAPI")

# Include routers
app.include_router(user.router)