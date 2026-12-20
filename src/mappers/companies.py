from collections.abc import Sequence

from src.models.companies import CompanyModel
from src.models.routes import RouteModel
from src.schemas.companies import CompanyCreate, CompanyRead, CompanyUpdate


class CompanyMapper:
    def to_read_one(self, orm_obj: CompanyModel) -> CompanyRead:
        return CompanyRead.model_validate(orm_obj)

    def to_read_many(self, orm_objs: Sequence[CompanyModel]) -> list[CompanyRead]:
        return [CompanyRead.model_validate(obj) for obj in orm_objs]

    def to_create(self, dto: CompanyCreate) -> CompanyModel:
        result = CompanyModel(**dto.model_dump(exclude={'routes'}))
        result.routes = [RouteModel(**route.model_dump()) for route in dto.routes]
        return result

    def to_update(self, existing_obj: CompanyModel, new_dto: CompanyUpdate) -> CompanyModel:
        existing_routes = {route.id: route for route in existing_obj.routes}

        data = new_dto.model_dump(exclude={'routes'})
        for key, value in data.items():
            setattr(existing_obj, key, value)

        if new_dto.routes:
            for route_dto in new_dto.routes:
                route_data = route_dto.model_dump(exclude={'id'}, exclude_none=True)
                route = existing_routes[route_dto.id]
                for key, value in route_data.items():
                    setattr(route, key, value)

        return existing_obj
