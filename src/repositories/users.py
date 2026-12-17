from uuid import UUID, uuid4
from sqlalchemy import update, select, text, literal
from sqlalchemy.dialects.postgresql import insert

from src.repositories.base import BaseRepository
from src.models.users import UserModel
from src.models.users_profiles import UserProfileModel


USER_LOCK_NAMESPACE = 1
EMAIL_LOCK_NAMESPACE = 2

class UserRepository(BaseRepository[UserModel]):
    model = UserModel

    async def create(self, user: UserModel) -> UUID | None:
        new_user = (insert(UserModel)
                    .values(username=user.username, email=user.email, role=user.role)
                    .on_conflict_do_nothing()
                    .returning(UserModel.id)
                    .cte('new_user'))
        stmt = (insert(UserProfileModel)
                .from_select(['id', 'user_id', 'fio', 'birth_date', 'gender'],
                             select(literal(uuid4()), new_user.c.id, literal(user.profile.fio),
                                    literal(user.profile.birth_date), literal(user.profile.gender)))
                .returning(UserProfileModel.user_id))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()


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
