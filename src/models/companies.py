import datetime
from sqlalchemy import String, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from uuid import UUID, uuid4

from src.models.base import Base
from src.models.companies_routes import companies_routes


class CompanyModel(Base):
    __tablename__ = 'companies'
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    name: Mapped[str] = mapped_column(String(256))
    transport_type: Mapped[str] = mapped_column(String(64))
    phone: Mapped[str] = mapped_column(String(32))
    routes: Mapped[list['RouteModel']] = relationship(
        secondary=companies_routes, back_populates='companies', lazy='selectin')
    created_at: Mapped[datetime.datetime] = mapped_column(server_default=text("TIMEZONE('utc', now())"))
    updated_at: Mapped[datetime.datetime] = mapped_column(onupdate=text("TIMEZONE('utc', now())"),
                                                          nullable=True)
    is_deleted: Mapped[bool] = mapped_column(server_default=text("false"))
