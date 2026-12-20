from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password
from app.models.user import User


async def create_user(db: AsyncSession, user_data: dict):
    first_name = user_data.get("first_name")
    last_name = user_data.get("last_name")
    email = user_data.get("email")
    password = user_data.get("password")

    if not isinstance(password, str) or not password.strip():
        raise HTTPException(
            status_code=400,
            detail="A non-empty password is required",
        )

    result = await db.execute(select(User).where(User.email == email))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=409, detail="User already exists")

    user = User(
        first_name=first_name,
        last_name=last_name,
        email=email,
        hashed_password=hash_password(password),
    )
    db.add(user)

    try:
        await db.commit()
        await db.refresh(user)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=409, detail="User already exists")
    except Exception:
        await db.rollback()
        raise

    return user


async def update_user(
    db: AsyncSession,
    user: User,
    user_data: dict,
):
    allowed_fields = {"first_name", "last_name", "email"}

    for field, value in user_data.items():
        if field not in allowed_fields:
            raise HTTPException(
                status_code=400,
                detail=f"Updating {field} is not allowed",
            )
        if value is None or (
            isinstance(value, str) and not value.strip()
        ):
            raise HTTPException(
                status_code=400,
                detail=f"{field} cannot be empty",
            )

    new_email = user_data.get("email")
    if new_email and new_email != user.email:
        result = await db.execute(
            select(User).where(User.email == new_email)
        )
        if result.scalar_one_or_none():
            raise HTTPException(status_code=409, detail="Email already exists")

    for field, value in user_data.items():
        setattr(user, field, value)

    try:
        await db.commit()
        await db.refresh(user)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=409, detail="Email already exists")
    except Exception:
        await db.rollback()
        raise

    return user
