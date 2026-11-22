from fastapi import APIRouter, Depends, status, Query
from uuid import UUID

from src.schemas.cities import CityCreate, CityUpdate
from src.services.cities import CityService
from src.dependencies.cities import get_service_read, get_service_cud


router = APIRouter(prefix="/cities", tags=["Города"])

@router.get('/{city_id}', status_code=status.HTTP_200_OK)
async def get_city(city_id: UUID, service: CityService = Depends(get_service_read)):
    return await service.get(city_id)

@router.get('', status_code=status.HTTP_200_OK)
async def get_cities(
        limit: int = Query(default=10, gt=0, le=100, description='Кол-во записей на странице'),
        cursor: UUID | None = Query(default=None, description='id последнего города предыдущей страницы'),
        service: CityService = Depends(get_service_read)):
    return await service.get_many(limit, cursor)

@router.post('', status_code=status.HTTP_201_CREATED)
async def create_city(city_data: CityCreate, service: CityService = Depends(get_service_cud)):
    return await service.create(city_data)

@router.put('/{city_id}', status_code=status.HTTP_204_NO_CONTENT)
async def edit_city(
        city_id: UUID,
        city_data: CityUpdate,
        service: CityService = Depends(get_service_cud)):
    return await service.update(city_id, city_data)

@router.delete('/{city_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_city(city_id: UUID, service: CityService = Depends(get_service_cud)):
    return await service.delete(city_id)
