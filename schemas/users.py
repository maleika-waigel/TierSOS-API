from pydantic import BaseModel, EmailStr, HttpUrl
from datetime import datetime, time


# class User(BaseModel):
#     id: int
#     email: EmailStr
#     hashed_password: str
#     favorites: list[Favorite]
#     created_at: datetime

class UserCreate(BaseModel):
    pass
class UserUpdate(BaseModel):
    pass
class UserResponse(BaseModel):
    pass



# class Favorite(BaseModel):
#     id: int
#     user_id: int
#     practice_id: int
#     user: User
#     practice: VeterinaryPractice
#     created_at: datetime

class FavoriteCreate(BaseModel):
    pass
class FavoriteUpdate(BaseModel):
    pass
class FavoriteResponse(BaseModel):
    pass