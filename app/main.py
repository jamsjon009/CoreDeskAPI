from fastapi import FastAPI
from app.database import engine
from app.models import user  # noqa

from app.database import Base

app = FastAPI(
    title="CoreDeskAPI",
    version="1.0.0",
    description="Backend API for Dashboard, CRM, and Letter Management"
)

Base.metadata.create_all(bind=engine)


@app.get("/")
def health_check():
    return {"status": "ok"}
