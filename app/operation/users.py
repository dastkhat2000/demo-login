from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user import User

async def create_user(db: AsyncSession, user_data: dict):

    full_name = user_data.get("full_name")
    email = user_data.get("email")
    password = user_data.get("password")



