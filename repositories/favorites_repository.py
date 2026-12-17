from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from models import Favorite, VeterinaryPractice, PracticeSpecies


def get_all_favorites(session: Session, user_id: int):
    stmt = (
        select(VeterinaryPractice)
        .join(Favorite)
        .where(Favorite.user_id == user_id)
        .options(
            selectinload(VeterinaryPractice.opening_hours),
            selectinload(VeterinaryPractice.emergency_duty),
            selectinload(VeterinaryPractice.practice_species)
            .selectinload(PracticeSpecies.species)
        )
    )

    practices = session.scalars(stmt).all()

    return practices


def add_favorite(session: Session, user_id: int, practice_id:int):
    favorite = Favorite(
        user_id=user_id,
        practice_id=practice_id
    )

    session.add(favorite)
    session.commit()

    return favorite


def delete_favorite(session: Session, user_id: int, practice_id: int):
    favorite = session.scalars(
        select(Favorite).where(
            Favorite.user_id == user_id,
            Favorite.practice_id == practice_id
        )
    ).one_or_none()

    if favorite is None:
        return False

    session.delete(favorite)
    session.commit()

    return True
