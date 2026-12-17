from uuid import UUID
from sqlalchemy.orm.attributes import set_committed_value

from src.exceptions import NotFoundError, ConflictError
from src.mappers.users import UserMapper
from src.repositories.users import UserRepository
from src.schemas.users import UserCreate, UserRead, UserUpdate


class UserService:
    def __init__(self, repository: UserRepository, mapper: UserMapper):
        self.repository = repository
        self.mapper = mapper


    async def get_existing(self, user_id: UUID):
        user = await self.repository.get_by_id(user_id)
        if not user:
            raise NotFoundError(f'Did not find User with this id: {user_id}')
        return user


    async def get(self, user_id: UUID) -> UserRead:
        user = await self.get_existing(user_id)
        return self.mapper.to_read_one(user)


    async def get_many(self, limit: int, cursor: UUID) -> list[UserRead]:
        users = await self.repository.get_all(limit, cursor)
        return self.mapper.to_read_many(users)


    async def create(self, user_data: UserCreate) -> UserRead:
        user_model = self.mapper.to_create(user_data)

        user_id = await self.repository.create(user_model)
        if user_id is None:
            raise ConflictError('User with this email already exists')

        new_user = await self.repository.get_by_id(user_id)
        return self.mapper.to_read_one(new_user)


    async def update(self, user_id: UUID, user_data: UserUpdate) -> UserRead:
        await self.repository.advisory_lock(str(user_id), user_data.email)

        if await self.repository.is_email_taken(user_data.email, user_id):
            raise ConflictError('User with this email already exists')

        existing_user = await self.get_existing(user_id)
        user_to_update = self.mapper.to_update(existing_user, user_data)
        updated_user = await self.repository.update(user_to_update)
        return self.mapper.to_read_one(updated_user)


    async def delete(self, user_id: UUID) -> None:
        await self.get_existing(user_id)
        await self.repository.delete([user_id])
