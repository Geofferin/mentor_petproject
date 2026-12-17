from uuid import UUID

from src.mappers.cities import CityMapper
from src.repositories.cities import CityRepository
from src.schemas.cities import CityCreate, CityRead, CityUpdate
from src.exceptions import NotFoundError


class CityService:
    def __init__(self, repository: CityRepository, mapper: CityMapper):
        self.repository = repository
        self.mapper = mapper


    async def get_existing(self, city_id: UUID):
        city = await self.repository.get_by_id(city_id)
        if not city:
            raise NotFoundError(f'Did not find City with this id: {city_id}')
        return city


    async def get(self, city_id: UUID) -> CityRead:
        city = await self.get_existing(city_id)
        return self.mapper.to_read_one(city)


    async def get_many(self, limit: int, cursor: UUID) -> list[CityRead]:
        cities = await self.repository.get_all(limit, cursor)
        return self.mapper.to_read_many(cities)


    async def create(self, city_data: CityCreate) -> CityRead:
        city_model = self.mapper.to_create(city_data)
        new_city = await self.repository.create(city_model)
        return self.mapper.to_read_one(new_city)


    async def update(self, city_id: UUID, city_data: CityUpdate) -> CityRead:
        existing_city = await self.get_existing(city_id)
        city_to_update = self.mapper.to_update(existing_city, city_data)
        updated_city = await self.repository.update(city_to_update)
        return self.mapper.to_read_one(updated_city)


    async def delete(self, city_id: UUID) -> None:
        await self.get_existing(city_id)
        await self.repository.delete([city_id])
