from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator, field_validator



class UserRegister(BaseModel):
    first_name: str = Field( min_length=2,max_length=50)
    last_name: str = Field(min_length=2,max_length=50)
    email: EmailStr


    password: str = Field(min_length=8,max_length=72)

    @field_validator("first_name", "last_name", mode="before")
    @classmethod
    def trim_names(cls, value: str) -> str:
        if isinstance(value, str):
            return value.strip()
        return value

class UserResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    created_at: datetime



    model_config = ConfigDict(from_attributes=True)

class UserLogin(BaseModel):
    email: EmailStr
    password: str



class UserUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    first_name: str | None = Field(default=None, min_length=2, max_length=50)
    last_name: str | None = Field(default=None, min_length=2, max_length=50)
    email: EmailStr | None = None

    @field_validator("first_name", "last_name", mode="before")
    @classmethod
    def trim_names(cls, value: str | None) -> str | None:
        if isinstance(value, str):
            return value.strip()
        return value

    @model_validator(mode="after")
    def validate_update(self):
        if not self.model_fields_set:
            raise ValueError("At least one field is required")

        for field in self.model_fields_set:
            value = getattr(self, field)

            if value is None:
                raise ValueError(f"{field} cannot be null")

        return self