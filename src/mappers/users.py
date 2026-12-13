from collections.abc import Sequence

from src.models.users import UserModel
from src.models.users_profiles import UserProfileModel
from src.schemas.users import UserCreate, UserUpdate, UserRead


class UserMapper:
    def to_read_one(self, orm_obj: UserModel) -> UserRead:
        return UserRead.model_validate(orm_obj)

    def to_read_many(self, orm_objs: Sequence[UserModel]) -> list[UserRead]:
        return [UserRead.model_validate(obj) for obj in orm_objs]

    def to_create(self, dto: UserCreate) -> UserModel:
        result = UserModel(**dto.model_dump(exclude={'profile'}))
        result.profile = UserProfileModel(**dto.profile.model_dump(exclude={'id, user_id'}))
        return result

    def to_update(self, existing_obj: UserModel, new_dto: UserUpdate) -> UserModel:
        data = new_dto.model_dump(exclude={'profile'})
        for key, value in data.items():
            setattr(existing_obj, key, value)

        if new_dto.profile:
            profile_data = new_dto.profile.model_dump()
            if not existing_obj.profile:
                existing_obj.profile = UserProfileModel(**profile_data)
            else:
                for key, value in profile_data.items():
                    setattr(existing_obj.profile, key, value)

        return existing_obj
