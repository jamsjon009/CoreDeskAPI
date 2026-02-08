from fastapi import FastAPI
from app.database import engine, Base

from app.endpoint import user, auth

# Create tables (optional if Alembic already migrated)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="CoreDeskAPI")
# Include routers
app.include_router(user.router)
app.include_router(auth.router)