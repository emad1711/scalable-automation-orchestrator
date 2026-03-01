from fastapi import FastAPI
from app.routes.recaptcha import router
from app.services.database import init_db

app = FastAPI(title="Recaptcha Automation API")

@app.on_event("startup")
def startup():
    init_db()

app.include_router(router)

@app.get("/")
def home():
    return {"message": "API is running successfully"}