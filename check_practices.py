from sqlalchemy.orm import Session
from database import engine
from models import VeterinaryPractice


with Session(engine) as session:
    practices = session.query(VeterinaryPractice).all()

    for practice in practices:
        print(practice.name)

    print(f"\nAnzahl der Praxen: {len(practices)}")