from sqlalchemy.orm import Session
from database import engine
from models import VeterinaryPractice, OpeningHours
from datetime import time


with (Session(engine) as session):

    practice = [
        VeterinaryPractice(
            name="Tierarztpraxis Ispringen GmbH",
            street="Gartenstraße",
            house_number="5",
            postal_code="75228",
            city="Ispringen",
            latitude=48.9160767,
            longitude=8.6701831,
            phone="+497231984422",
            email="info@tierarztpraxis-ispringen.de",
            website="https://tierarztpraxis-ispringen.de/",
            opening_hours=[
                OpeningHours(weekday=0, opens_at=time(9, 0), closes_at=time(11, 30)),
                OpeningHours(weekday=0, opens_at=time(15, 0), closes_at=time(18, 0)),
                OpeningHours(weekday=1, opens_at=time(15, 0), closes_at=time(18, 0)),
                OpeningHours(weekday=2, opens_at=time(9, 0), closes_at=time(11, 30)),
                OpeningHours(weekday=3, opens_at=time(9, 0), closes_at=time(11, 30)),
                OpeningHours(weekday=3, opens_at=time(15, 0), closes_at=time(19, 0)),
                OpeningHours(weekday=4, opens_at=time(15, 0), closes_at=time(18, 0))
            ]
        ),
        VeterinaryPractice(
            name="Dr. med. vet. Dan Tapalaga",
            street="Alter Göbricher Weg",
            house_number="75",
            postal_code="75177",
            city="Pforzheim",
            latitude=48.9153577,
            longitude=8.70776066,
            phone="+497231565855",
            emergency_phone="+491721340148",
            email="info@tierarztpraxis-tapalaga.de",
            website="https://www.tierarztpraxis-tapalaga.de/",
            opening_hours=[
                OpeningHours(weekday=0, opens_at=time(10, 0), closes_at=time(12, 0)),
                OpeningHours(weekday=0, opens_at=time(14, 30), closes_at=time(18, 0)),

                OpeningHours(weekday=1, opens_at=time(10, 0), closes_at=time(12, 0)),
                OpeningHours(weekday=1, opens_at=time(14, 30), closes_at=time(18, 0)),

                OpeningHours(weekday=2, opens_at=time(10, 0), closes_at=time(12, 0)),

                OpeningHours(weekday=3, opens_at=time(10, 0), closes_at=time(12, 0)),
                OpeningHours(weekday=3, opens_at=time(14, 30), closes_at=time(18, 0)),

                OpeningHours(weekday=4, opens_at=time(10, 0), closes_at=time(12, 0)),
                OpeningHours(weekday=4, opens_at=time(14, 30), closes_at=time(18, 0)),

                OpeningHours(weekday=5, opens_at=time(10, 0), closes_at=time(12, 0))
            ]
        ),
        VeterinaryPractice(
            name="Kleintierpraxis Kräutle",
            street="Bilfinger Straße",
            house_number="1a",
            postal_code="75203",
            city="Königsbach-Stein",
            latitude=48.96078,
            longitude=8.6415751,
            phone="+497232318469",
            email="oliver.kraeutle@t-online.de",
            website="https://www.tierarzt-onlineverzeichnis.de/tierarztpraxis/75203-koenigsbach-stein/dr-oliver-kraeutle/5162/"
        ),
        VeterinaryPractice(
            name="Tierarztpraxis Dr. med. vet. Bea Redinger-Kraus",
            street="Ölbronner Straße",
            house_number="19",
            postal_code="75245",
            city="Neulingen",
            latitude=48.9716108,
            longitude=8.7281351,
            phone="+4972374849730",
            email="info@tier-aerztin.de",
            website="https://www.tier-aerztin.de/",
            opening_hours=[
                OpeningHours(weekday=0, opens_at=time(10, 0), closes_at=time(12, 0)),
                OpeningHours(weekday=0, opens_at=time(16, 0), closes_at=time(18, 0)),

                OpeningHours(weekday=1, opens_at=time(10, 0), closes_at=time(12, 0)),
                OpeningHours(weekday=1, opens_at=time(16, 0), closes_at=time(18, 0)),

                OpeningHours(weekday=2, opens_at=time(15, 0), closes_at=time(18, 0)),

                OpeningHours(weekday=3, opens_at=time(15, 0), closes_at=time(18, 0)),

                OpeningHours(weekday=4, opens_at=time(10, 0), closes_at=time(12, 0))
            ]
        ),
        VeterinaryPractice(
            name="Tierarzt-Praxis Niefern",
            street="Hebelstraße",
            house_number="10",
            postal_code="75223",
            city="Niefern",
            latitude=48.9170961,
            longitude=8.7826903,
            phone="+49723381738",
            email="praxis@tierarzt-niefern.de",
            website="https://tierarzt-niefern.de/"
        ),
        VeterinaryPractice(
            name="Tierarztpraxis Wurmberg",
            street="Im Welschen Feld",
            house_number="8/1",
            postal_code="75449",
            city="Wurmberg",
            latitude=48.8765556,
            longitude=8.799459,
            phone="+4970449092193",
            emergency_phone="+491729413218",
            email="info@tierarztpraxis-wurmberg.de",
            website="https://www.tierarztpraxis-wurmberg.de/",
            opening_hours=[
                OpeningHours(weekday=0, opens_at=time(8, 0), closes_at=time(12, 0)),
                OpeningHours(weekday=0, opens_at=time(16, 0), closes_at=time(18, 0)),
                OpeningHours(weekday=1, opens_at=time(8, 0), closes_at=time(12, 0)),
                OpeningHours(weekday=1, opens_at=time(16, 0), closes_at=time(18, 0)),
                OpeningHours(weekday=2, opens_at=time(8, 0), closes_at=time(12, 0)),
                OpeningHours(weekday=2, opens_at=time(16, 0), closes_at=time(18, 0)),
                OpeningHours(weekday=3, opens_at=time(8, 0), closes_at=time(12, 0)),
                OpeningHours(weekday=3, opens_at=time(16, 0), closes_at=time(18, 0)),
                OpeningHours(weekday=4, opens_at=time(8, 0), closes_at=time(12, 0)),
                OpeningHours(weekday=4, opens_at=time(16, 0), closes_at=time(18, 0))
            ]
        ),
        VeterinaryPractice(
            name="Kleintierpraxis Dr. med. vet. A. Fischer",
            street="Pflegmühleweg",
            house_number="90",
            postal_code="75438",
            city="Knittlingen",
            latitude=49.024284,
            longitude=8.7403858,
            phone="+4970439580275",
            email="info@kleintierpraxis-fischer.net",
            website="https://www.kleintierpraxis-fischer.net/",
            opening_hours=[
                OpeningHours(weekday=0, opens_at=time(11, 0), closes_at=time(13, 0)),
                OpeningHours(weekday=0, opens_at=time(16, 0), closes_at=time(18, 0)),
                OpeningHours(weekday=1, opens_at=time(11, 0), closes_at=time(13, 0)),
                OpeningHours(weekday=2, opens_at=time(11, 0), closes_at=time(13, 0)),
                OpeningHours(weekday=2, opens_at=time(17, 0), closes_at=time(19, 0)),
                OpeningHours(weekday=3, opens_at=time(11, 0), closes_at=time(13, 0)),
                OpeningHours(weekday=3, opens_at=time(14, 0), closes_at=time(16, 0)),
                OpeningHours(weekday=4, opens_at=time(11, 0), closes_at=time(13, 0)),
            ]
        ),
        VeterinaryPractice(
            name="Kleintierpraxis Salzhofen",
            street="Salzhofen",
            house_number="3",
            postal_code="75015",
            city="Bretten",
            latitude=49.0189599,
            longitude=8.6963295,
            phone="+497252936415",
            email="kleintierpraxis@salzhofen.de",
            website="https://kleintierpraxis.salzhofen.de/",
            opening_hours=[
                OpeningHours(weekday=0, opens_at=time(16, 30), closes_at=time(18, 0)),
                OpeningHours(weekday=1, opens_at=time(8, 0), closes_at=time(9, 0)),
                OpeningHours(weekday=2, opens_at=time(16, 30), closes_at=time(18, 0)),
                OpeningHours(weekday=3, opens_at=time(8, 0), closes_at=time(9, 0)),
                OpeningHours(weekday=4, opens_at=time(16, 30), closes_at=time(18, 0)),
            ]
        )
    ]
    session.add_all(practice)
    session.commit()
