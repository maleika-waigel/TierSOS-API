import os
from typing import Annotated
from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
import jwt
from pwdlib import PasswordHash
from database import engine
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import select
from models import User, Favorite, VeterinaryPractice, PracticeSpecies

from schemas.users import UserResponse


load_dotenv()
app = FastAPI()

JWT_KEY = os.getenv("JWT_KEY")

if not JWT_KEY:
    raise RuntimeError("JWT_KEY ist nicht in der Umgebung konfiguriert.")


password_hash = PasswordHash.recommended()


# Verwendet pwdlib und gibt den Passwort-Hash zurück.
def create_password_hash(password: str):
    """
    Erstellt aus dem Passwort ein Hash.

    :param password:
    :return:
    """
    hash_str = password_hash.hash(password)

    return hash_str


def check_password(password: str, hash_str: str):
    """
    Überprüft das das Passwort gültig ist.

    :param password:
    :param hash_str:
    :return: True | False
    """
    return password_hash.verify(password, hash_str)


# Verwendet PyJWT und gibt das erzeugte JWT zurück.
def create_jwt(user_id: int):
    """
    Erzeugt ein JWT und gibt es zurück.

    :param user_id: Id des Benutzers, für den das Token erstellt wird.
    :return str: Token
    """
    time_now = datetime.now(timezone.utc)
    expiration_time = time_now + timedelta(minutes=30)

    data = {
        'sub': str(user_id), # Erwartet laut JWT-Spezifikation einen String
        'exp': expiration_time
    }

    return jwt.encode(data, JWT_KEY, algorithm="HS256")


def decode_jwt(token: str):
    """
    Gibt die enthaltenen Daten (Payload) als Dictionary zurück.

    :return: Dict
    """
    return jwt.decode(
        token,
        JWT_KEY,
        algorithms=["HS256"],
        options={"require": ["exp", "sub"]}
    )


# def check_jwt_is_valid(token: str) -> bool:
#     """
#     Überprüft ob der Token gültig ist.
#
#     :param token:
#     :return: True | False
#     """
#     try:
#         decode_jwt(token)
#         return True
#     except jwt.InvalidTokenError:
#         print("Invalid Token")
#         return False



# Mit OAuth2PasswordBearer() wird festgelegt, wie FastAPI einen Token aus einer Anfrage ausliest
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")



def get_user_by_id(session: Session, user_id: int):
    """
    Ruft einen Benutzer anhand seiner ID ab.

    :param session: Aktuelle Datenbanksitzung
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


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    """
    Ermittelt den aktuellen Benutzer anhand des übergebenen Tokens.

    :param token: Token, der über oauth2_scheme aus dem HTTP-Header ausgelesen wird
    :return: Benutzer-Objekt, wenn der Benutzer existiert
    :raises HTTPException: Wenn kein gültiger Benutzer ermittelt werden kann
    """
    try:
        payload = decode_jwt(token)
        user_id = int(payload["sub"])
    except (jwt.InvalidTokenError, ValueError, KeyError):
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


@app.post("/token")
async def login(
        # `OAuth2PasswordRequestForm` vorgefertigte FastAPI-Klasse zum Entgegennehmen der Login-Daten
        # Erwartet standardmäßig die Felder "username" und "password"
        # Auch wenn TierSOS später die E-Mail-Adresse als Login verwendet,
        # heißt das Formularfeld weiterhin "username".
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

    # Datenbankabfrage
    with Session(engine) as session:
        stmt = (
            select(User)
            .where(User.email == form_email)
        )
        user = session.scalars(stmt).one_or_none()

    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")

    user_id = user.id
    db_hash = user.hashed_password

    if check_password(password=form_password, hash_str=db_hash):
        return {"access_token": create_jwt(user_id), "token_type": "bearer"}
    else:
        raise HTTPException(status_code=400, detail="Incorrect username or password")


@app.get("/users/me", response_model=UserResponse)
async def read_users_me(
    current_user: Annotated[User, Depends(get_current_user)],
):
    """
    Gibt das Profil des aktuell angemeldeten Benutzers zurück.

    :param current_user: Aktueller Benutzer, ermittelt durch get_current_user
    :return: Benutzerobjekt mit den Profildaten
    """
    return current_user