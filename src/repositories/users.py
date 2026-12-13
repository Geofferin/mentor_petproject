from uuid import UUID
from sqlalchemy import update

from src.repositories.base import BaseRepository
from src.models.users import UserModel
from src.models.users_profiles import UserProfileModel


class UserRepository(BaseRepository[UserModel]):
    model = UserModel

    async def delete(self, obj_ids: list[UUID]) -> None:
        await self.db.execute(
            update(UserProfileModel).where(UserProfileModel.user_id.in_(obj_ids)).values(is_deleted=True))
        await super().delete(obj_ids)
