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


    async def get_many(self, limit: int, cursor: UUID | None) -> list[UserRead]:
        users = await self.repository.get_all(limit, cursor)
        return self.mapper.to_read_many(users)


    async def create(self, user_data: UserCreate) -> UserRead:
        user_model = self.mapper.to_create(user_data)
        new_user = await self.repository.create_user(user_model)
        if not new_user:
            raise ConflictError('User with this email already exists')

        profile = user_model.profile
        profile.user_id = new_user.id
        await self.repository.create_profile(profile)

        set_committed_value(new_user, 'profile', profile)
        return self.mapper.to_read_one(new_user)


    async def update(self, user_id: UUID, user_data: UserUpdate) -> None:
        await self.repository.advisory_lock(str(user_id), user_data.email)

        if await self.repository.is_email_taken(user_data.email, user_id):
            raise ConflictError('User with this email already exists')

        existing_user = await self.get_existing(user_id)
        updated_user = self.mapper.to_update(existing_user, user_data)
        await self.repository.update(updated_user)


    async def delete(self, user_id: UUID) -> None:
        await self.get_existing(user_id)
        await self.repository.delete([user_id])
