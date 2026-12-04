from pydantic import BaseModel, ConfigDict, EmailStr, HttpUrl
from datetime import datetime, time


# class OpeningHours(BaseModel):
#     id: int
#     practice_id: int
#     weekday: int
#     opens_at: time
#     closes_at: time

class OpeningHoursCreate(BaseModel):
    pass

class OpeningHoursUpdate(BaseModel):
    pass

class OpeningHoursResponse(BaseModel):
    pass


# class EmergencyDuty(BaseModel):
#     id: int
#     practice_id: int
#     valid_from: datetime | None = None
#     valid_until: datetime | None = None
#     is_permanent: bool
#     source: str | None = None
#     last_verified_at: datetime | None = None
#     verification_status: str | None = None

class EmergencyDutyCreate(BaseModel):
    pass
class EmergencyDutyUpdate(BaseModel):
    pass
class EmergencyDutyResponse(BaseModel):
    pass



# class Species(BaseModel):
#     id: int
#     name: str

class SpeciesCreate(BaseModel):
    pass
class SpeciesUpdate(BaseModel):
    pass
class SpeciesResponse(BaseModel):
    pass



# class PracticeSpecies(BaseModel):
#     id: int
#     practice_id: int
#     species_id: int
#     species: str

class PracticeSpeciesCreate(BaseModel):
    pass
class PracticeSpeciesUpdate(BaseModel):
    pass
class PracticeSpeciesResponse(BaseModel):
    pass



# class Vet(BaseModel):
#     model_config = ConfigDict(from_attributes=True)
#
#     id: int
#     name: str
#     street: str
#     house_number: str
#     postal_code: str
#     city: str
#     latitude: float
#     longitude: float
#     phone: str
#     emergency_phone: str | None = None
#     email: EmailStr | None = None
#     website: HttpUrl | None = None
#     opening_hours: list[OpeningHours] | None = None
#     emergency_duty: list[EmergencyDuty] | None = None
#     favorites: list[Favorite] | None = None
#     practice_species: list[PracticeSpecies] | None = None
#     created_at: datetime
#     last_verified_at: datetime | None = None


class VetCreate(BaseModel):
    name: str
    street: str
    house_number: str
    postal_code: str
    city: str
    latitude: float
    longitude: float
    phone: str
    emergency_phone: str | None = None
    email: EmailStr | None = None
    website: HttpUrl | None = None
    opening_hours: list[OpeningHoursCreate] | None = None
    emergency_duty: list[EmergencyDutyCreate] | None = None
    practice_species: list[PracticeSpeciesCreate] | None = None
    last_verified_at: datetime | None = None


class VetUpdate(BaseModel):
    pass


class VetListResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    street: str
    house_number: str
    postal_code: str
    city: str
    phone: str
    emergency_phone: str | None = None
    website: HttpUrl | None = None


class VetResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    street: str
    house_number: str
    postal_code: str
    city: str
    phone: str
    emergency_phone: str | None = None
    email: EmailStr | None = None
    website: HttpUrl | None = None
    opening_hours: list[OpeningHoursResponse] | None = None
    emergency_duty: list[EmergencyDutyResponse] | None = None
    practice_species: list[PracticeSpeciesResponse] | None = None
    created_at: datetime
    last_verified_at: datetime | None = None