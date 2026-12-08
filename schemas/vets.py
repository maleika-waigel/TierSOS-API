from pydantic import BaseModel, ConfigDict, EmailStr, HttpUrl
from datetime import datetime, time


class OpeningHoursCreate(BaseModel):
    weekday: int
    opens_at: time
    closes_at: time

class OpeningHoursUpdate(BaseModel):
    weekday: int | None = None
    opens_at: time | None = None
    closes_at: time | None = None

class OpeningHoursResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    practice_id: int
    weekday: int
    opens_at: time
    closes_at: time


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
    valid_from: datetime | None = None
    valid_until: datetime | None = None
    is_permanent: bool
    source: str | None = None
    last_verified_at: datetime | None = None
    verification_status: str | None = None

class EmergencyDutyUpdate(BaseModel):
    valid_from: datetime | None = None
    valid_until: datetime | None = None
    is_permanent: bool | None = None
    source: str | None = None
    last_verified_at: datetime | None = None
    verification_status: str | None = None

class EmergencyDutyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    practice_id: int
    valid_from: datetime | None = None
    valid_until: datetime | None = None
    is_permanent: bool
    source: str | None = None
    last_verified_at: datetime | None = None
    verification_status: str | None = None


class SpeciesCreate(BaseModel):
    name: str

class SpeciesUpdate(BaseModel):
    name: str

class SpeciesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str



# class PracticeSpecies(BaseModel):
#     id: int
#     practice_id: int
#     species_id: int
#     species: str

class PracticeSpeciesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    practice_id: int
    species_id: int
    species: SpeciesResponse


class PracticeSpeciesCreate(BaseModel):
    practice_id: int
    species_id: int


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
    name: str | None = None
    street: str | None = None
    house_number: str | None = None
    postal_code: str | None = None
    city: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    phone: str | None = None
    emergency_phone: str | None = None
    email: EmailStr | None = None
    website: HttpUrl | None = None
    opening_hours: list[OpeningHoursCreate] | None = None
    emergency_duty: list[EmergencyDutyCreate] | None = None
    practice_species: list[PracticeSpeciesCreate] | None = None
    last_verified_at: datetime | None = None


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


class VetSearch(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    street: str
    house_number: str
    postal_code: str
    city: str
    latitude: float
    longitude: float
    distance: float | int
    phone: str
    emergency_phone: str | None = None
    email: EmailStr | None = None
    website: HttpUrl | None = None
    opening_hours: list[OpeningHoursResponse] | None = None
    emergency_duty: list[EmergencyDutyResponse] | None = None
    practice_species: list[PracticeSpeciesResponse] | None = None
    created_at: datetime
    last_verified_at: datetime | None = None