from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr

from schemas.vets import VetResponse


class FavoriteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    practice: VetResponse
    created_at: datetime


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    favorites: list[FavoriteResponse]
    created_at: datetime


class UserWithHash(UserResponse):
    hashed_password: str


class CreateUser(BaseModel):
    email: EmailStr
    password: str