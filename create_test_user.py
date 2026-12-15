from sqlalchemy.orm import Session
from database import engine
from models import User
from services.users_service import create_password_hash


email = "test@google.com"
password = "test1234"

hashed_password = create_password_hash(password)

with Session(engine) as session:
    user = User(
        email=email,
        hashed_password=hashed_password
    )

    session.add(user)
    session.commit()

print("Testbenutzer wurde angelegt.")
