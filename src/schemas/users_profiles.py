from pydantic import BaseModel, ConfigDict, Field
from datetime import date
from uuid import UUID
from typing import Annotated


class UserProfileCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra='forbid')

    fio: Annotated[str, Field(min_length=1, max_length=256)]
    birth_date: date
    gender: Annotated[str, Field(min_length=1, max_length=16)]


class UserProfileUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra='forbid')

    fio: Annotated[str, Field(min_length=1, max_length=256)]
    birth_date: date
    gender: Annotated[str, Field(min_length=1, max_length=16)]


class UserProfileRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    fio: str
    birth_date: date
    gender: str
