from pydantic import BaseModel, EmailStr
from datetime import datetime
from vets import VetResponse


# class User(BaseModel):
#     id: int
#     email: EmailStr
#     hashed_password: str
#     favorites: list[Favorite]
#     created_at: datetime

class UserCreate(BaseModel):
    email: EmailStr
    hashed_password: str
    favorites: list[FavoriteCreate] | None = None
    created_at: datetime


class UserUpdate(BaseModel):
    email: EmailStr
    hashed_password: str
    favorites: list[FavoriteUpdate] | None = None


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    favorites: list[FavoriteCreate]
    created_at: datetime


# class Favorite(BaseModel):
#     id: int
#     user_id: int
#     practice_id: int
#     user: User
#     practice: VeterinaryPractice
#     created_at: datetime

class FavoriteCreate(BaseModel):
    user_id: int
    practice_id: int
    user: User
    practice: VetResponse
    created_at: datetime

class FavoriteDelete(BaseModel):
    user_id: int
    practice_id: int
    user: User
    practice: VetResponse
    created_at: datetime


class FavoriteUpdate(BaseModel):
    pass


class FavoriteResponse(BaseModel):
    pass
