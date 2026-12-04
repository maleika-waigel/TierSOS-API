from sqlalchemy.orm import Session
from database import engine
from models import VeterinaryPractice
from sqlalchemy import select


with Session(engine) as session:
    practices = session.query(VeterinaryPractice).all()

    for practice in practices:
        print(practice.name)

    print(f"\nAnzahl der Praxen: {len(practices)}")
    

# session = Session(engine)
#
#     stmt = select(User).where(User.name.in_(["spongebob", "sandy"]))
#
#     for user in session.scalars(stmt):
#         print(user)