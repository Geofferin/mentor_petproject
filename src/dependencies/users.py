from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.db import get_read_session, get_cud_session
from src.repositories.users import UserRepository
from src.mappers.users import UserMapper
from src.services.users import UserService


def get_user_repository_read(db: AsyncSession = Depends(get_read_session)) -> UserRepository:
    return UserRepository(db)

def get_user_repository_cud(db: AsyncSession = Depends(get_cud_session)) -> UserRepository:
    return UserRepository(db)

def get_mapper() -> UserMapper:
    return UserMapper()

def get_service_read(
        repository: UserRepository = Depends(get_user_repository_read),
        mapper: UserMapper = Depends(get_mapper),
) -> UserService:
    return UserService(repository, mapper)

def get_service_cud(
        repository: UserRepository = Depends(get_user_repository_cud),
        mapper: UserMapper = Depends(get_mapper),
) -> UserService:
    return UserService(repository, mapper)
