from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.engine import get_db
from app.schemas.user import UserRegister, UserResponse, UserLogin
from app.operation.users import create_user
from app.services.auth_service import authenticate_user


router = APIRouter(
    prefix="/users",
    tags=["users"],
)


@router.get("/")
def home():
    return {
        "message": "welcome to streaming platform",
        "status": "Running"
    }


@router.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
async def register_user(
    user: UserRegister,
    db: AsyncSession = Depends(get_db)
):
    return await create_user(db, user.model_dump())


@router.post("/login", response_model=UserResponse)
async def login_user(
        user: UserLogin,
        db: AsyncSession = Depends(get_db),
):
    authenticated_user = await authenticate_user(db, user.email, user.password)
    return authenticated_user



