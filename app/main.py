import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.db.engine import engine
from app.db.base import Base


from app.routers.users import router as users_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    await engine.dispose()

app = FastAPI(
    title="Streaming Platform API",
    description="Backend API for our multi-destination streaming platform",
    version="0.1.0",
    lifespan=lifespan
)

app.include_router(users_router)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

















    