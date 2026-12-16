import jwt
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from database import engine
from models import User
from repositories.users_repository import (
    get_user_by_email,
    get_user_by_id,
    email_is_unique,
    insert_user
)
from schemas.users import UserResponse, CreateUser
from services.users_service import (
    check_password,
    create_jwt,
    decode_jwt,
    create_password_hash
)


router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    """
    Ermittelt den aktuellen Benutzer anhand des übergebenen Tokens.

    :param token: Token, der über oauth2_scheme aus dem HTTP-Header ausgelesen wird
    :return: Benutzer-Objekt, wenn der Benutzer existiert
    :raises HTTPException: Wenn kein gültiger Benutzer ermittelt werden kann
    """
    try:
        payload = decode_jwt(token)
        user_id = int(payload["sub"])
    except (jwt.InvalidTokenError, ValueError, TypeError, KeyError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    with Session(engine) as session:
        user = get_user_by_id(session, user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user


@router.post("/api/v1/auth/login")
def login(
        form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
):
    """
    Überprüft die Anmeldedaten und gibt bei erfolgreicher Anmeldung einen Token zurück.

    :param form_data: Ein Objekt der Klasse OAuth2PasswordRequestForm
        Anmeldedaten mit Benutzername und Passwort
    :return: Dictionary mit access_token und token_type
    :raises HTTPException: Wenn der Benutzer nicht existiert oder das Passwort falsch ist
    """
    form_email = form_data.username
    form_password = form_data.password

    with Session(engine) as session:
        user = get_user_by_email(session, form_email)

    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")

    user_id = user.id
    db_hash = user.hashed_password

    if check_password(password=form_password, hash_str=db_hash):
        return {"access_token": create_jwt(user_id), "token_type": "bearer"}
    else:
        raise HTTPException(status_code=400, detail="Incorrect username or password")


@router.get("/api/v1/users/me", response_model=UserResponse)
def get_user(
        current_user: Annotated[User, Depends(get_current_user)]
):
    """
    Gibt das Profil des aktuell angemeldeten Benutzers zurück.

    :param current_user: Aktueller Benutzer, ermittelt durch get_current_user
    :return: Benutzerobjekt mit den Profildaten
    """
    return current_user


@router.post("/api/v1/auth/register", response_model=UserResponse)
def create_user(user_data: CreateUser):
    """
    Neuen Benutzer registrieren.

    :param: user_data: Registrierungsdaten des neuen Benutzers
    :return: Neu angelegtes Benutzerobjekt
    """
    email = user_data.email
    password = user_data.password

    with Session(engine) as session:

        if not email_is_unique(session, email):
            raise HTTPException(status_code=400, detail="Email already registered")

        hashed_password = create_password_hash(password)

        user = insert_user(session, email, hashed_password)

        return user





#
#
# @router.delete("/api/v1/users/me")
# def delete_user():
#     """
#     Eigenes Benutzerkonto löschen.
#
#     :param:
#     :return:
#     """
#     pass