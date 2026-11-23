from fastapi import APIRouter

router = APIRouter()


@router.post("/api/v1/auth/register")
def create_user():
    """
    Neuen Benutzer registrieren.

    :param:
    :return:
    """
    pass


@router.post("/api/v1/auth/login")
def user_login():
    """
    Anmelden und JWT erhalten.

    :param:
    :return:
    """
    pass


@router.get("/api/v1/users/me")
def get_user():
    """
    Eigenes Benutzerprofil abrufen.

    :param:
    :return:
    """
    pass


@router.delete("/api/v1/users/me")
def delete_user():
    """
    Eigenes Benutzerkonto löschen.

    :param:
    :return:
    """
    pass