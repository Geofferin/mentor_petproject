from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Generic, TypeVar, Sequence
from uuid import UUID

from src.models.base import Base


ModelType = TypeVar('ModelType', bound=Base)

class BaseRepository(Generic[ModelType]):
    model: type[ModelType]

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, obj_id: UUID) -> ModelType | None:
        result = await self.db.execute(select(self.model)
            .where(self.model.id == obj_id, self.model.is_deleted.is_(False)))
        return result.scalars().first()

    async def get_all(self, limit: int, after_id: UUID | None = None) -> Sequence[ModelType]:
        query = select(self.model).where(self.model.is_deleted.is_(False))
        if after_id:
            query = query.where(self.model.id > after_id)
        result = await self.db.execute(query.order_by(self.model.id).limit(limit))
        return result.scalars().all()

    async def create(self, obj: ModelType) -> ModelType:
        self.db.add(obj)
        await self.db.flush()
        return obj

    async def update(self, obj: ModelType) -> None:
        self.db.add(obj)
        await self.db.flush()

    async def delete(self, obj_ids: list[UUID]) -> None:
        await self.db.execute(update(self.model).where(self.model.id.in_(obj_ids)).values(is_deleted=True))
        await self.db.flush()
