import os
from datetime import datetime, timedelta, timezone

import jwt
from dotenv import load_dotenv
from pwdlib import PasswordHash


load_dotenv()
JWT_KEY = os.getenv("JWT_KEY")

if not JWT_KEY:
    raise RuntimeError("JWT_KEY ist nicht in der Umgebung konfiguriert.")


password_hash = PasswordHash.recommended()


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

