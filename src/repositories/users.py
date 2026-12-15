from uuid import UUID
from sqlalchemy import update, select, text
from sqlalchemy.dialects.postgresql import insert

from src.repositories.base import BaseRepository
from src.models.users import UserModel
from src.models.users_profiles import UserProfileModel


USER_LOCK_NAMESPACE = 1
EMAIL_LOCK_NAMESPACE = 2

class UserRepository(BaseRepository[UserModel]):
    model = UserModel

    async def create_user(self, obj: UserModel) -> UserModel | None:
        result = await self.db.execute(
            insert(UserModel)
            .values(username=obj.username, email=obj.email, role=obj.role)
            .on_conflict_do_nothing()
            .returning(UserModel))
        return result.scalar_one_or_none()


    async def create_profile(self, profile: UserProfileModel) -> None:
        self.db.add(profile)
        await self.db.flush()


    async def advisory_lock(self, user_id: str, email: str) -> None:
        await self.db.execute(
            text('SELECT pg_advisory_xact_lock(:user_ns, hashtext(:user_id)), ' 
                 'pg_advisory_xact_lock(:email_ns, hashtext(:email))'),
            {'user_ns': USER_LOCK_NAMESPACE, 'user_id': user_id,
             'email_ns': EMAIL_LOCK_NAMESPACE, 'email': email})


    async def is_email_taken(self, email: str, user_id: UUID) -> bool:
        result = await self.db.execute(
            select(UserModel.id).where(UserModel.email == email, UserModel.id != user_id).limit(1))
        return result.first() is not None


    async def delete(self, obj_ids: list[UUID]) -> None:
        await self.db.execute(
            update(UserProfileModel).where(UserProfileModel.user_id.in_(obj_ids)).values(is_deleted=True))
        await super().delete(obj_ids)
