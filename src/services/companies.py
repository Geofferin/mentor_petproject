from uuid import UUID

from src.exceptions import NotFoundError
from src.mappers.companies import CompanyMapper
from src.repositories.companies import CompanyRepository
from src.schemas.companies import CompanyCreate, CompanyRead, CompanyUpdate


class CompanyService:
    def __init__(self, repository: CompanyRepository, mapper: CompanyMapper):
        self.repository = repository
        self.mapper = mapper


    async def get_existing(self, company_id: UUID):
        company = await self.repository.get_by_id(company_id)
        if not company:
            raise NotFoundError(f'Did not find Company with this id: {company_id}')
        return company


    async def get(self, company_id: UUID) -> CompanyRead:
        company = await self.get_existing(company_id)
        return self.mapper.to_read_one(company)


    async def get_many(self, limit: int, cursor: UUID | None) -> list[CompanyRead]:
        companies = await self.repository.get_all(limit, cursor)
        return self.mapper.to_read_many(companies)


    async def create(self, company_data: CompanyCreate) -> CompanyRead:
        company_model = self.mapper.to_create(company_data)
        new_company = await self.repository.create(company_model)
        return self.mapper.to_read_one(new_company)


    async def update(self, company_id: UUID, company_data: CompanyUpdate) -> None:
        existing_company = await self.get_existing(company_id)
        updated_company = self.mapper.to_update(existing_company, company_data)
        await self.repository.update(updated_company)


    async def delete(self, company_id: UUID) -> None:
        await self.get_existing(company_id)
        await self.repository.delete([company_id])
