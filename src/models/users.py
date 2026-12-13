import datetime
from sqlalchemy import String, text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from uuid import UUID, uuid4

from src.models.base import Base
from src.models.users_profiles import UserProfileModel


class UserModel(Base):
    __tablename__ = 'users'

    __table_args__ = (UniqueConstraint('email', name='unique_users_email'),)

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    username: Mapped[str] = mapped_column(String(256))
    email: Mapped[str] = mapped_column(String(256))
    role: Mapped[str] = mapped_column(String(64))
    profile: Mapped['UserProfileModel | None'] = relationship(lazy='selectin', uselist=False)
    created_at: Mapped[datetime.datetime] = mapped_column(server_default=text("TIMEZONE('utc', now())"))
    updated_at: Mapped[datetime.datetime] = mapped_column(onupdate=text("TIMEZONE('utc', now())"),
                                                          nullable=True)
    is_deleted: Mapped[bool] = mapped_column(server_default=text("false"))
