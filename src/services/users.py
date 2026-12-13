from uuid import UUID
from sqlalchemy.exc import IntegrityError

from src.exceptions import NotFoundError, ConflictError
from src.mappers.users import UserMapper
from src.repositories.users import UserRepository
from src.schemas.users import UserCreate, UserRead, UserUpdate


class UserService:
    def __init__(self, repository: UserRepository, mapper: UserMapper):
        self.repository = repository
        self.mapper = mapper


    def _raise_if_email_conflict(self, exc: IntegrityError) -> None:
        if 'unique_users_email' in str(exc.orig).lower():
            raise ConflictError('User with this email already exists') from exc
        raise exc


    async def get_existing(self, user_id: UUID):
        user = await self.repository.get_by_id(user_id)
        if not user:
            raise NotFoundError(f'Did not find User with this id: {user_id}')
        return user


    async def get(self, user_id: UUID) -> UserRead:
        user = await self.get_existing(user_id)
        return self.mapper.to_read_one(user)


    async def get_many(self, limit: int, cursor: UUID | None) -> list[UserRead]:
        users = await self.repository.get_all(limit, cursor)
        return self.mapper.to_read_many(users)


    async def create(self, user_data: UserCreate) -> UserRead:
        user_model = self.mapper.to_create(user_data)
        try:
            new_user = await self.repository.create(user_model)
        except IntegrityError as exc:
            self._raise_if_email_conflict(exc)
        return self.mapper.to_read_one(new_user)


    async def update(self, user_id: UUID, user_data: UserUpdate) -> None:
        existing_user = await self.get_existing(user_id)
        updated_user = self.mapper.to_update(existing_user, user_data)
        try:
            await self.repository.update(updated_user)
        except IntegrityError as exc:
            self._raise_if_email_conflict(exc)


    async def delete(self, user_id: UUID) -> None:
        await self.get_existing(user_id)
        await self.repository.delete([user_id])
