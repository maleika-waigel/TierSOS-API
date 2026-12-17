from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from database import engine
from dependencies.auth import get_current_user
from models import User
from repositories.users_repository import (
    email_is_unique,
    insert_user,
    remove_user
)
from schemas.users import UserResponse, CreateUser, UserDeleteResponse
from services.users_service import (
    create_password_hash,
    authenticate_user
)


router = APIRouter()


@router.post("/api/v1/auth/login")
def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
):
    """
    Überprüft die Anmeldedaten und gibt bei erfolgreicher Anmeldung einen
    Token zurück.

    :param form_data: Ein Objekt der Klasse OAuth2PasswordRequestForm
        Anmeldedaten mit Benutzername und Passwort
    :return: Dictionary mit access_token und token_type
    :raises HTTPException: Wenn der Benutzer nicht existiert oder das
    Passwort falsch ist
    """
    with Session(engine) as session:
        token = authenticate_user(
            session,
            form_data.username,
            form_data.password
        )

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return {"access_token": token, "token_type": "bearer"}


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
    Legt einen neuen Benutzer an.

    :param user_data: Registrierungsdaten mit E-Mail-Adresse und Passwort
    :return: Neu angelegtes Benutzerobjekt
    :raises HTTPException: Wenn die E-Mail-Adresse bereits registriert ist
    """
    email = user_data.email
    password = user_data.password

    with Session(engine) as session:

        if not email_is_unique(session, email):
            raise HTTPException(
                status_code=400,
                detail="Email already registered"
            )

        hashed_password = create_password_hash(password)

        user = insert_user(session, email, hashed_password)

        return user


@router.delete("/api/v1/users/me", response_model=UserDeleteResponse)
def delete_user(
        current_user: Annotated[User, Depends(get_current_user)]
):
    """
    Löscht das Benutzerkonto des aktuell angemeldeten Benutzers.

    :param current_user: Aktueller Benutzer, ermittelt durch get_current_user
    :return: Dictionary mit der ID des gelöschten Benutzers
    :raises HTTPException: Wenn das Benutzerkonto nicht gelöscht werden konnte
    """
    user_id = current_user.id

    with Session(engine) as session:
        if not remove_user(session, user_id):
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

    return {"id": user_id}
