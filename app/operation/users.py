from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User
from app.core.security import hash_password, password_hash, verify_password
from fastapi import HTTPException
from app.core.security import password_hash, verify_password



async def create_user(db: AsyncSession, user_data: dict):

    full_name = user_data.get("full_name")
    email = user_data.get("email")
    password = user_data.get("password")

    if not full_name or not email or not password:
        raise HTTPException(status_code=400, detail="Full name, email and password are required")

    if not isinstance(password, str):
        raise HTTPException(
            status_code=400,
            detail="Password must be a string"
        )
    hashed_password = hash_password(password)


    query = select(User).where(User.email==email)
    result = await db.execute(query)
    existing_user = result.scalar_one_or_none()

    if not existing_user:
        user = User(
            full_name = full_name,
            email = email,
            hashed_password= hashed_password

        )
    else:
        raise HTTPException(status_code=409, detail="User already exists")

    db.add(user)

    try:
        await db.commit()
        await db.refresh(user)
    except Exception:
        await db.rollback()
        raise

    return user




async def update_user(
    db: AsyncSession,
    user: User,
    user_data: dict
):
    allowed_fields = {"full_name", "email"}

    for field, value in user_data.items():
        if field not in allowed_fields:
            raise HTTPException(
                status_code=400,
                detail=f"Updating {field} is not allowed"
            )

        if value is None:
            raise HTTPException(
                status_code=400,
                detail=f"{field} cannot be empty"
            )

    new_email = user_data.get("email")

    if new_email and new_email != user.email:
        result = await db.execute(
            select(User).where(User.email == new_email)
        )
        existing_user = result.scalar_one_or_none()

        if existing_user:
            raise HTTPException(
                status_code=409,
                detail="Email already exists"
            )

    for field, value in user_data.items():
        setattr(user, field, value)

    try:
        await db.commit()
        await db.refresh(user)
    except Exception:
        await db.rollback()
        raise

    return user





