from fastapi import FastAPI, Depends
from app.schemas.user import UserRegister
from app.db.engine import get_db
from sqlalchemy.ext.asyncio import AsyncSession
app = FastAPI(
    title="Streaming Platform API",
    description="Backend API for our multi-destination streaming platform",
    version="0.1.0"
)
@app.get("/")
def home():
    return {
        "message": "welcome to streaming platform",
        "status": "Running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.post("/register")
def register_user(user: UserRegister):
    return {
        "message": "user registeration data recieved successfully",
        "full_name": user.full_name,
        "email": user.email,
    }



















    