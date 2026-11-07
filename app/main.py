import uvicorn
from fastapi import FastAPI, Depends
from app.schemas.user import UserRegister
from app.db.engine import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from app.routers.users import router as users_router

app = FastAPI(
    title="Streaming Platform API",
    description="Backend API for our multi-destination streaming platform",
    version="0.1.0"
)

app.include_router(users_router)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

















    