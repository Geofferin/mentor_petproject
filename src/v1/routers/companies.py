from fastapi import APIRouter, Depends, status, Query
from uuid import UUID

from src.schemas.companies import CompanyCreate, CompanyUpdate, CompanyRead
from src.services.companies import CompanyService
from src.dependencies.companies import get_service_read, get_service_cud


router = APIRouter(prefix="/companies", tags=["Компании"])

@router.get('/{company_id}', status_code=status.HTTP_200_OK)
async def get_company(company_id: UUID, service: CompanyService = Depends(get_service_read)):
    return await service.get(company_id)

@router.get('', status_code=status.HTTP_200_OK)
async def get_companies(
        limit: int = Query(default=10, gt=0, le=100, description='Кол-во записей на странице'),
        cursor: UUID | None = Query(default=None, description='id последней компании предыдущей страницы'),
        service: CompanyService = Depends(get_service_read)):
    return await service.get_many(limit, cursor)

@router.post('', status_code=status.HTTP_201_CREATED)
async def create_company(company_data: CompanyCreate, service: CompanyService = Depends(get_service_cud)):
    return await service.create(company_data)

@router.put('/{company_id}', status_code=status.HTTP_204_NO_CONTENT)
async def edit_company(
        company_id: UUID,
        company_data: CompanyUpdate,
        service: CompanyService = Depends(get_service_cud)):
    return await service.update(company_id, company_data)

@router.delete('/{company_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_company(company_id: UUID, service: CompanyService = Depends(get_service_cud)):
    return await service.delete(company_id)
