from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator



class UserRegister(BaseModel):
    full_name: str = Field( min_length=2,max_length=100)
    email: EmailStr


    password: str = Field(min_length=8,max_length=72)

class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    created_at: datetime



    model_config = ConfigDict(from_attributes=True)

class UserLogin(BaseModel):
    email: EmailStr
    password: str



class UserUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    full_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    email: EmailStr | None = None

    @model_validator(mode="after")
    def validate_update(self):
        if not self.model_fields_set:
            raise ValueError("At least one field is required")

        for field in self.model_fields_set:
            value = getattr(self, field)

            if value is None:
                raise ValueError(f"{field} cannot be null")

            if isinstance(value, str) and not value.strip():
                raise ValueError(f"{field} cannot be empty")

        return self