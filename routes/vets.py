from fastapi import APIRouter
from schemas.vets import VetListResponse, VetResponse
from sqlalchemy.orm import Session, selectinload
from database import engine
from models import VeterinaryPractice
from sqlalchemy import select


router = APIRouter()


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
            )
        )
        practice = session.scalars(stmt).one()
        return practice


@router.get("/api/v1/search")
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
    practices = []

    if species is not None:
        # Praxen nach Tierart filtern
        pass