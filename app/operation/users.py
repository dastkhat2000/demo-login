from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user import User
from app.core.security import password_hash, hash_password


async def create_user(db: AsyncSession, user_data: dict):

    full_name = user_data.get("full_name")
    email = user_data.get("email")
    password = user_data.get("password")
    hashed_password = hash_password(password)



