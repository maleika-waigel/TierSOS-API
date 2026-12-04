from fastapi import APIRouter
from schemas.vets import VetResponse
from sqlalchemy.orm import Session
from database import engine
from models import VeterinaryPractice


router = APIRouter()


@router.get("/api/v1/vets", response_model=list[VetResponse])
def get_all_vets():
    """Gibt alle Praxen / Kliniken zurück."""
    with Session(engine) as session:
        practices = session.query(VeterinaryPractice).all()
        return practices


@router.get("/api/v1/vets/{vet_id}")
def get_vet(vet_id: int):
    """Gibt eine einzelne Praxis anhand ihrer ID zurück."""
    pass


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