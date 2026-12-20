from src.repositories.base import BaseRepository
from src.models.companies import CompanyModel


class CompanyRepository(BaseRepository[CompanyModel]):
    model = CompanyModel
