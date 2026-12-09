from fastapi import APIRouter
from schemas.vets import (
    VetListResponse,
    VetResponse,
    VetSearch
)
from sqlalchemy.orm import Session, selectinload
from database import engine
from models import (
    VeterinaryPractice,
    PracticeSpecies,
    Species,
    OpeningHours,
    EmergencyDuty
)
from sqlalchemy import select, or_, and_
import math
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

router = APIRouter()


def calculate_distance(
        lat1: float,
        lon1: float,
        lat2: float,
        lon2: float
):
    """
    Berechnet anhand der Koordinaten die Entfernung (Fluglinie)
    von einer Tierpraxis und dem Tierhalter.

    :param lat1: Breitengrad von Standort 1 (z.B. Tierarztpraxis)
    :param lon1: Längengrad von Standort 1
    :param lat2: Breitengrad von Standort 2 (z.B. Standort des Tierhalters)
    :param lon2: Längengrad von Standort 2

    :return: Entfernung zwischen Tierpraxis und Tierhalter
    """
    earth_radius = 6371

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)

    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    a = (
            math.sin((lat2 - lat1) / 2) ** 2
            + math.cos(lat1) * math.cos(lat2)
            * math.sin((lon2 - lon1) / 2) ** 2
    )

    c = (
        2 * math.atan2(
            math.sqrt(a), math.sqrt(1 - a)
        )
    )

    return earth_radius * c


@router.get("/api/v1/vets", response_model=list[VetListResponse])
def get_all_vets():
    """Gibt alle Praxen / Kliniken zurück."""
    with Session(engine) as session:
        practices = session.query(VeterinaryPractice).all()
        return practices


@router.get("/api/v1/vets/{vet_id}", response_model=VetResponse)
def get_vet(vet_id: int):
    """Gibt eine einzelne Praxis anhand ihrer ID zurück."""
    with Session(engine) as session:
        stmt = (
            select(VeterinaryPractice)
            .where(VeterinaryPractice.id == vet_id)
            .options(
                selectinload(VeterinaryPractice.opening_hours),
                selectinload(VeterinaryPractice.emergency_duty),
                selectinload(VeterinaryPractice.practice_species)
                .selectinload(PracticeSpecies.species)
            )
        )
        practice = session.scalars(stmt).one()
        return practice


@router.get("/api/v1/search", response_model=list[VetSearch])
def search_practices(
        latitude: float,
        longitude: float,
        species: str | None = None,
        only_available: bool | None = None
):
    """
    Sucht nach Tierarztpraxen und Tierkliniken.
    Die Ergebnisse werden anhand der Entfernung zum übermittelten Standort sortiert.
    Bei angemeldeten Benutzern werden passende Favoriten bevorzugt ganz oben angezeigt.

    :param latitude: Breitengrad des Suchstandorts
    :param longitude: Längengrad des Suchstandorts
    :param species: gewünschte Tierart (optional)
    :param only_available: Suchergebnisse auf aktuell geöffnete bzw. als verfügbar
        gemeldete Praxen und Kliniken beschränken (optional)

    :return: JSON
    """

    with Session(engine) as session:

        stmt = (
            select(VeterinaryPractice)
            .options(
                selectinload(VeterinaryPractice.opening_hours),
                selectinload(VeterinaryPractice.practice_species)
                .selectinload(PracticeSpecies.species),
                selectinload(VeterinaryPractice.emergency_duty),
            )
        )

        if species is not None:
            # Nach Tierart filtern
            stmt = (
                stmt
                .where(
                    VeterinaryPractice.practice_species.any(
                        PracticeSpecies.species.has(
                            Species.name == species
                        )
                    )
                )
            )

        if only_available:
            now_utc = datetime.now(timezone.utc)

            german_time = now_utc.astimezone(ZoneInfo("Europe/Berlin"))
            current_day = german_time.weekday()
            current_time = german_time.time()

            stmt = (
                stmt
                .where(
                    or_(
                        # Reguläre Öffnungszeiten
                        VeterinaryPractice.opening_hours.any(
                            and_(
                                OpeningHours.weekday == current_day,
                                OpeningHours.opens_at <= current_time,
                                OpeningHours.closes_at >= current_time
                            )
                        ),

                        # Zeitlich begrenzter Notdienst
                        VeterinaryPractice.emergency_duty.any(
                            and_(
                                EmergencyDuty.valid_from.is_not(None),
                                EmergencyDuty.valid_until.is_not(None),
                                EmergencyDuty.valid_from <= now_utc,
                                EmergencyDuty.valid_until >= now_utc
                            )
                        ),

                        # Dauerhafter Notdienst
                        VeterinaryPractice.emergency_duty.any(
                            EmergencyDuty.is_permanent.is_(True)
                        )
                    )
                )
            )

        practices = session.scalars(stmt).all()

        for practice in practices:
            distance = calculate_distance(
                practice.latitude,
                practice.longitude,
                latitude,
                longitude
            )
            practice.distance = distance

        practices = sorted(
            practices,
            key=lambda vet: vet.distance
        )

        return practices
