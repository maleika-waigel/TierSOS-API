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


def insert_user(session: Session, email: str, password_hash: str):
    """
    Fügt einen neuen Benutzer in die Datenbank ein.

    :param session: Aktuelle Datenbanksitzung
    :param email: E-Mail-Adresse des neuen Benutzers
    :param password_hash: Passwort-Hash des neuen Benutzers
    :return: das neu angelegte User-Objekt
    """
    user = User(
        email=email,
        hashed_password=password_hash
    )

    session.add(user)
    session.commit()

    return get_user_by_id(session, user.id)


def remove_user(session: Session, user_id: int) -> bool:
    """
    Löscht einen Benutzer inklusive seiner Favoriten.

    :param session: Aktuelle Datenbanksitzung
    :param user_id: ID des Benutzers
    :return: True, wenn der Benutzer gelöscht wurde, sonst False
    """
    user = session.get(User, user_id)

    if user is None:
        return False

    session.delete(user)
    session.commit()

    return True


def email_is_unique(session: Session, email: str) -> bool:
    """
    Prüft, ob eine E-Mail-Adresse bereits in der Datenbank vorhanden ist.

    :param session: Aktuelle Datenbanksitzung
    :param email: E-Mail-Adresse
    :return: True | False
    """
    stmt = (
        select(User)
        .where(User.email == email)
    )
    return session.scalars(stmt).one_or_none() is None
