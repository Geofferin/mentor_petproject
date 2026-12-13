from pydantic import BaseModel, ConfigDict, Field
from uuid import UUID
from typing import Annotated


class RouteCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra='forbid')

    origin_city: Annotated[str, Field(min_length=1, max_length=256)]
    destination_city: Annotated[str, Field(min_length=1, max_length=256)]
    distance: Annotated[float, Field(gt=0)]


class RouteUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra='forbid')

    id: UUID
    origin_city: Annotated[str, Field(min_length=1, max_length=256)] | None = None
    destination_city: Annotated[str, Field(min_length=1, max_length=256)] | None = None
    distance: Annotated[float, Field(gt=0)] | None = None


class RouteRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    origin_city: str
    destination_city: str
    distance: float