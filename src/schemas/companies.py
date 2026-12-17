from pydantic import BaseModel, ConfigDict, Field
from uuid import UUID
from typing import Annotated

from src.schemas.routes import RouteRead, RouteCreate, RouteUpdate


class CompanyCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra='forbid')

    name: Annotated[str, Field(min_length=1, max_length=256)]
    transport_type: Annotated[str, Field(min_length=1, max_length=64)]
    phone: Annotated[str, Field(min_length=1, max_length=32)]
    routes: Annotated[list[RouteCreate], Field(min_length=1, max_length=10)]


class CompanyUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra='forbid')

    name: Annotated[str, Field(min_length=1, max_length=256)]
    transport_type: Annotated[str, Field(min_length=1, max_length=64)]
    phone: Annotated[str, Field(min_length=1, max_length=32)]
    routes: Annotated[list[RouteUpdate], Field(min_length=1, max_length=10)] | None = None


class CompanyRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    transport_type: str
    phone: str
    routes: list[RouteRead] = []