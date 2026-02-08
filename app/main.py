from fastapi import FastAPI

app = FastAPI(
    title="CoreDeskAPI",
    version="1.0.0",
    description="Backend API for Dashboard, CRM, and Letter Management"
)

@app.get("/")
def health_check():
    return {"status": "ok"}
