import datetime
from sqlalchemy import String, text, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from uuid import UUID, uuid4

from src.models.base import Base
from src.models.companies_routes import companies_routes


class RouteModel(Base):
    __tablename__ = 'routes'
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    origin_city: Mapped[str] = mapped_column(String(256))
    destination_city: Mapped[str] = mapped_column(String(256))
    distance: Mapped[float] = mapped_column(Float)
    companies: Mapped[list['CompanyModel']] = relationship(
        secondary=companies_routes, back_populates='routes', lazy='raise')
    created_at: Mapped[datetime.datetime] = mapped_column(server_default=text("TIMEZONE('utc', now())"))
    updated_at: Mapped[datetime.datetime] = mapped_column(onupdate=text("TIMEZONE('utc', now())"),
                                                          nullable=True)
    is_deleted: Mapped[bool] = mapped_column(server_default=text("false"))
