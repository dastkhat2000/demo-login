from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, DateTime, Boolean
from app.db.base import Base
from datetime import datetime,timezone

class User(Base):
    __tablename__ = "users"

    id : Mapped[int] = mapped_column(primary_key=True, index=True)

    first_name : Mapped[str] = mapped_column(String(50),nullable=False)
    last_name : Mapped[str] = mapped_column(String(50),nullable=False)

    email: Mapped[str] = mapped_column(
            String(255),
            index=True ,
            unique=True,
            nullable=False,
    )

    hashed_password: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    created_at : Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    is_active : Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )