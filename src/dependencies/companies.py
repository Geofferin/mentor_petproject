from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.db import get_read_session, get_cud_session
from src.repositories.companies import CompanyRepository
from src.mappers.companies import CompanyMapper
from src.services.companies import CompanyService


def get_company_repository_read(db: AsyncSession = Depends(get_read_session)) -> CompanyRepository:
    return CompanyRepository(db)

def get_company_repository_cud(db: AsyncSession = Depends(get_cud_session)) -> CompanyRepository:
    return CompanyRepository(db)

def get_mapper() -> CompanyMapper:
    return CompanyMapper()

def get_service_read(
        repository: CompanyRepository = Depends(get_company_repository_read),
        mapper: CompanyMapper = Depends(get_mapper),
) -> CompanyService:
    return CompanyService(repository, mapper)

def get_service_cud(
        repository: CompanyRepository = Depends(get_company_repository_cud),
        mapper: CompanyMapper = Depends(get_mapper),
) -> CompanyService:
    return CompanyService(repository, mapper)
