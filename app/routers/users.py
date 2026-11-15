from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.engine import get_db
from app.schemas.user import UserRegister, UserResponse, UserUpdate
from app.schemas.token import Token
from app.operation.users import create_user, update_user
from app.services.auth_service import authenticate_user
from app.core.jwt import create_access_token
from app.core.dependencies import get_current_user
from app.models import User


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



@router.post("/login", response_model=Token)
async def login_user(
        form_data: OAuth2PasswordRequestForm = Depends(),
        db: AsyncSession = Depends(get_db),
):
    authenticated_user = await authenticate_user(
        db,
        form_data.username,
        form_data.password
    )

    access_token = create_access_token(
        data={"sub": str(authenticated_user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }



@router.get("/me", response_model=UserResponse)
async def get_me(
    current_user: User = Depends(get_current_user)
):
    return current_user



@router.patch("/me", response_model=UserResponse)
async def update_me(
        user_data : UserUpdate,
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user)
):
    return await update_user(
        db,
        current_user,
        user_data.model_dump(exclude_unset=True),
    )