from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "TierSOS API funktioniert!"}


@app.get("/api/v1/search")
def search_practices(
        latitude: float,
        longitude: float,
        species: str | None = None,
        only_available: bool | None =None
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
    pass