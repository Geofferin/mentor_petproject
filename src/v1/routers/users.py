from fastapi import APIRouter, Depends, status, Query
from uuid import UUID

from src.schemas.users import UserCreate, UserUpdate, UserRead
from src.services.users import UserService
from src.dependencies.users import get_service_read, get_service_cud


router = APIRouter(prefix="/users", tags=["Пользователи"])

@router.get('/{user_id}', status_code=status.HTTP_200_OK)
async def get_user(user_id: UUID, service: UserService = Depends(get_service_read)):
    return await service.get(user_id)

@router.get('', status_code=status.HTTP_200_OK)
async def get_users(
        limit: int = Query(default=10, gt=0, le=100, description='Кол-во записей на странице'),
        cursor: UUID | None = Query(default=None, description='id последнего пользователя предыдущей страницы'),
        service: UserService = Depends(get_service_read)):
    return await service.get_many(limit, cursor)

@router.post('', status_code=status.HTTP_201_CREATED)
async def create_user(user_data: UserCreate, service: UserService = Depends(get_service_cud)):
    return await service.create(user_data)

@router.put('/{user_id}', status_code=status.HTTP_204_NO_CONTENT)
async def edit_user(
        user_id: UUID,
        user_data: UserUpdate,
        service: UserService = Depends(get_service_cud)):
    return await service.update(user_id, user_data)

@router.delete('/{user_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: UUID, service: UserService = Depends(get_service_cud)):
    return await service.delete(user_id)
