"""User Pydantic schemas."""

from pydantic import BaseModel, ConfigDict


class UserBase(BaseModel):
    """Base schema for user data."""

    email: str


class UserCreate(UserBase):
    """Schema for creating a user."""

    password: str


class UserResponse(UserBase):
    """Schema for returning user data."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    is_active: bool
