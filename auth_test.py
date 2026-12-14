import os
from typing import Annotated
from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
import jwt
from pwdlib import PasswordHash


load_dotenv()

JWT_KEY = os.getenv("JWT_KEY")


fake_users_db = {
    "johndoe": {
        "username": "johndoe",
        "full_name": "John Doe",
        "email": "johndoe@example.com",
        "hashed_password": "fakehashedsecret",
        "disabled": False,
    },
    "alice": {
        "username": "alice",
        "full_name": "Alice Wonderson",
        "email": "alice@example.com",
        "hashed_password": "fakehashedsecret2",
        "disabled": True,
    },
}

app = FastAPI()

password_hash = PasswordHash.recommended()


def fake_hash_password(password: str):
    """
    Erstellt einen simulierten Hash aus dem übergebenen Passwort.

    :param password: Passwort
    :return: Simulierter Hash
    """
    return "fakehashed" + password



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


def check_jwt_is_valid(token: str) -> bool:
    """
    Überprüft ob der Token gültig ist.

    :param token:
    :return: True | False
    """
    try:
        decode_jwt(token)
        return True
    except jwt.InvalidTokenError:
        print("Invalid Token")
        return False



# Mit OAuth2PasswordBearer() wird festgelegt, wie FastAPI einen Token aus einer Anfrage ausliest
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


class User(BaseModel):
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None


class UserInDB(User):
    hashed_password: str


def get_user(db, username: str):
    """
    Ruft die Benutzerinformationen inklusive gehashtem Passwort ab.

    :param db: Datenbank mit den Benutzerdaten
    :param username: Benutzername
    :return: UserInDB-Objekt oder None, wenn der Benutzer nicht existiert
    """
    if username in db:
        user_dict = db[username]
        return UserInDB(**user_dict)


def fake_decode_token(token):
    """
    Ermittelt den Benutzer anhand des übergebenen Tokens.
    In diesem Beispiel wird der Token direkt als Benutzername verwendet.
    Es findet keine echte JWT-Validierung statt.

    :param token: Übergebener Token
    :return: UserInDB-Objekt oder None, wenn der Benutzer nicht existiert
    """
    user = get_user(fake_users_db, token)
    return user


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    """
    Ermittelt den aktuellen Benutzer anhand des übergebenen Tokens.

    :param token: Token, der über oauth2_scheme aus dem HTTP-Header ausgelesen wird
    :return: UserInDB-Objekt, wenn der Benutzer existiert
    :raises HTTPException: Wenn kein gültiger Benutzer ermittelt werden kann
    """
    user = fake_decode_token(token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


async def get_current_active_user(
    current_user: Annotated[User, Depends(get_current_user)],
):
    """
    Gibt den aktuellen Benutzer zurück, wenn sein Konto aktiv ist.

    :param current_user: Aktueller Benutzer, ermittelt durch get_current_user
    :return: Aktiver Benutzer
    :raises HTTPException: Wenn das Benutzerkonto deaktiviert ist
    """
    if current_user.disabled:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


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

    :param form_data: Anmeldedaten mit Benutzername und Passwort
    :return: Dictionary mit access_token und token_type
    :raises HTTPException: Wenn der Benutzer nicht existiert oder das Passwort falsch ist
    """
    user_dict = fake_users_db.get(form_data.username)
    if not user_dict:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    user = UserInDB(**user_dict)
    hashed_password = fake_hash_password(form_data.password)
    if not hashed_password == user.hashed_password:
        raise HTTPException(status_code=400, detail="Incorrect username or password")

    # `user.username` muss später der echte JWT sein
    return {"access_token": user.username, "token_type": "bearer"}


@app.get("/users/me")
async def read_users_me(
    current_user: Annotated[User, Depends(get_current_active_user)],
):
    """
    Gibt das Profil des aktuell angemeldeten und aktiven Benutzers zurück.

    :param current_user: Aktueller Benutzer, ermittelt durch get_current_active_user
    :return: Benutzerobjekt mit den Profildaten
    """
    return current_user