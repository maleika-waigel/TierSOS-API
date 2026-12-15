from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from models import User, Favorite, VeterinaryPractice, PracticeSpecies


def get_user_by_id(session: Session, user_id: int):
    """
    Ruft einen Benutzer anhand seiner ID ab.

    :param session: aktuelle Datenbanksitzung
    :param user_id: ID des Benutzers
    :return: User-Objekt oder None, wenn der Benutzer nicht existiert
    """
    stmt = (
        select(User)
        .where(User.id == user_id)
        .options(
            selectinload(User.favorites)
            .selectinload(Favorite.practice)
            .selectinload(VeterinaryPractice.opening_hours),

            selectinload(User.favorites)
            .selectinload(Favorite.practice)
            .selectinload(VeterinaryPractice.emergency_duty),

            selectinload(User.favorites)
            .selectinload(Favorite.practice)
            .selectinload(VeterinaryPractice.practice_species)
            .selectinload(PracticeSpecies.species)
        )
    )
    user = session.scalars(stmt).one_or_none()
    return user


def get_user_by_email(session: Session, form_email: str):
    """
    Ruft einen Benutzer anhand seiner E-Mail ab.

    :param session: aktuelle Datenbanksitzung
    :param form_email: E-Mail-Adresse des Benutzers
    :return: User-Objekt oder None
    """
    stmt = (
        select(User)
        .where(User.email == form_email)
    )
    return session.scalars(stmt).one_or_none()