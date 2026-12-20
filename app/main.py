from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from app.db.base import Base
from app.db.engine import engine
from app.models import User  # noqa: F401 - register model metadata
from app.routers.users import router as users_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(
    title="Streaming Platform API",
    description="Backend API for our multi-destination streaming platform",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(users_router)


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
