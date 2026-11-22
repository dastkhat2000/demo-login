import pytest
from fastapi import HTTPException
from sqlalchemy import select


from app.operation.users import create_user
from app.core.security import verify_password
from app.models.user import User


@pytest.mark.asyncio
async def test_create_user_success(db_session):
    user_data = {
        "first_name": "Ali",
        "last_name": "Ahmadi",
        "email": "ali@example.com",
        "password": "StrongPass123"
    }

    user = await create_user(db_session, user_data)

    assert isinstance(user, User)
    assert user.id is not None
    assert user.first_name == "Ali"
    assert user.last_name == "Ahmadi"
    assert user.email == "ali@example.com"
    assert user.hashed_password != "StrongPass123"
    assert verify_password(
        "StrongPass123",
        user.hashed_password
    )




@pytest.mark.asyncio
async def test_create_user_duplicate_email(db_session):
    user_data = {
        "first_name": "Ali",
        "last_name": "Ahmadi",
        "email": "ali@example.com",
        "password": "StrongPass123"
    }

    await create_user(db_session, user_data)

    with pytest.raises(HTTPException) as exc_info:
        await create_user(db_session, user_data)

    assert exc_info.value.status_code == 409
    assert exc_info.value.detail == "User already exists"


@pytest.mark.asyncio
async def test_create_user_without_password(db_session):
    user_data = {
        "first_name": "Reza",
        "last_name": "Ahmadi",
        "email": "reza@example.com",
        "password": None
    }

    with pytest.raises(HTTPException) as exc_info:
        await create_user(db_session, user_data)

    assert exc_info.value.status_code == 400
    assert exc_info.value.detail == "Password is required"

@pytest.mark.asyncio
async def test_create_user_persisted_in_database(db_session):
    user_data = {
        "first_name": "Sara",
        "last_name": "Ahmadi",
        "email": "sara@example.com",
        "password": "StrongPass123"
    }

    await create_user(db_session, user_data)

    result = await db_session.execute(
        select(User).where(User.email == "sara@example.com")
    )
    saved_user = result.scalar_one_or_none()

    assert saved_user is not None
    assert saved_user.first_name == "Sara"
    assert saved_user.last_name == "Ahmadi"