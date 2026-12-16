import jwt
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from database import engine
from repositories.users_repository import get_user_by_id
from services.users_service import decode_jwt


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