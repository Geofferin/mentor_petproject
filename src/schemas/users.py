from pydantic import BaseModel, ConfigDict, Field, EmailStr
from uuid import UUID
from typing import Annotated

from src.schemas.users_profiles import UserProfileRead, UserProfileCreate, UserProfileUpdate


class UserCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra='forbid')

    username: Annotated[str, Field(min_length=1, max_length=256)]
    email: EmailStr
    role: Annotated[str, Field(min_length=1, max_length=64)]
    profile: UserProfileCreate


class UserUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra='forbid')

    username: Annotated[str, Field(min_length=1, max_length=256)]
    email: EmailStr
    role: Annotated[str, Field(min_length=1, max_length=64)]
    profile: UserProfileUpdate | None = None


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    username: str
    email: EmailStr
    role: str
    profile: UserProfileRead | None = None
