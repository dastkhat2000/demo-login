from fastapi import FastAPI
from app.schemas import UserRegister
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



















    