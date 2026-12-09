from sqlalchemy.orm import Session
from sqlalchemy import select
from database import engine
from models import (
    VeterinaryPractice,
    OpeningHours,
    EmergencyDuty,
    Species,
    PracticeSpecies
)
from datetime import datetime, time, timezone


verified_at = datetime(2026, 12, 8, tzinfo=timezone.utc)


practices = [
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
            OpeningHours(weekday=4, opens_at=time(15, 0), closes_at=time(18, 0)),
        ],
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
            OpeningHours(weekday=5, opens_at=time(10, 0), closes_at=time(12, 0)),
        ],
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
        website="https://www.tierarzt-onlineverzeichnis.de/tierarztpraxis/75203-koenigsbach-stein/dr-oliver-kraeutle/5162/",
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
            OpeningHours(weekday=4, opens_at=time(10, 0), closes_at=time(12, 0)),
        ],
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
        website="https://tierarzt-niefern.de/",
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
            OpeningHours(weekday=4, opens_at=time(16, 0), closes_at=time(18, 0)),
        ],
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
        ],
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
        ],
    ),
]


additional_practices = [

    # Pforzheim

    VeterinaryPractice(
        name="Tierärztliche Gemeinschaftspraxis Dres. Nowakowski",
        street="Dieselstraße",
        house_number="13",
        postal_code="75173",
        city="Pforzheim",
        latitude=48.88712,
        longitude=8.68377,
        phone="+497231418345",
        email="info@tierarztpraxis-pforzheim.de",
        website="https://tierarztpraxis-pforzheim.de/",
        last_verified_at=verified_at,
        opening_hours=[
            OpeningHours(weekday=0, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=0, opens_at=time(15, 30), closes_at=time(18, 30)),

            OpeningHours(weekday=1, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=1, opens_at=time(15, 30), closes_at=time(18, 30)),

            OpeningHours(weekday=2, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=2, opens_at=time(15, 30), closes_at=time(18, 30)),

            OpeningHours(weekday=3, opens_at=time(10, 0), closes_at=time(12, 0)),

            OpeningHours(weekday=4, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=4, opens_at=time(15, 30), closes_at=time(18, 30))
        ]
    ),

    VeterinaryPractice(
        name="Tiergesundheitszentrum Obere Hard – Dr. Andreas Kirsch",
        street="Oberer Hardweg",
        house_number="16",
        postal_code="75181",
        city="Pforzheim",
        latitude=48.862300,
        longitude=8.699157,
        phone="+49723121096",
        email="info@tierarztpraxis-kirsch.de",
        website="https://www.tierarztpraxis-kirsch.de/",
        last_verified_at=verified_at,
        opening_hours=[
            OpeningHours(weekday=0, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=0, opens_at=time(16, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=1, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=1, opens_at=time(16, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=2, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=2, opens_at=time(16, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=3, opens_at=time(10, 0), closes_at=time(12, 0)),

            OpeningHours(weekday=4, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=4, opens_at=time(16, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=5, opens_at=time(10, 0), closes_at=time(12, 0))
        ]
    ),


    # Bretten

    VeterinaryPractice(
        name="Tierarztpraxis Natalie Zitsch",
        street="Bahnhofstraße",
        house_number="32",
        postal_code="75015",
        city="Bretten",
        latitude=49.03771,
        longitude=8.69622,
        phone="+49725295650",
        email="praxis@tierarztpraxis-bretten.de",
        website="https://tierarztpraxis-bretten.de/",
        last_verified_at=verified_at,
        opening_hours=[
            OpeningHours(weekday=0, opens_at=time(9, 30), closes_at=time(11, 30)),
            OpeningHours(weekday=0, opens_at=time(16, 0), closes_at=time(18, 0)),

            OpeningHours(weekday=1, opens_at=time(9, 30), closes_at=time(11, 30)),
            OpeningHours(weekday=1, opens_at=time(16, 0), closes_at=time(18, 0)),

            OpeningHours(weekday=2, opens_at=time(9, 30), closes_at=time(11, 30)),

            OpeningHours(weekday=3, opens_at=time(9, 30), closes_at=time(11, 30)),
            OpeningHours(weekday=3, opens_at=time(16, 0), closes_at=time(18, 0)),

            OpeningHours(weekday=4, opens_at=time(9, 30), closes_at=time(11, 30)),
            OpeningHours(weekday=4, opens_at=time(16, 0), closes_at=time(18, 0)),

            OpeningHours(weekday=5, opens_at=time(10, 0), closes_at=time(12, 0))
        ]
    ),


    # Vaihingen an der Enz

    VeterinaryPractice(
        name="Kleintierpraxis Khelladi",
        street="Grabenstraße",
        house_number="17",
        postal_code="71665",
        city="Vaihingen an der Enz",
        latitude=48.93306,
        longitude=8.95838,
        phone="+497042950248",
        emergency_phone="+4915206625097",
        email="info@kleintierpraxis-khelladi.de",
        website="https://www.kleintierpraxis-khelladi.de/",
        last_verified_at=verified_at,
        opening_hours=[
            OpeningHours(weekday=0, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=0, opens_at=time(15, 0), closes_at=time(18, 0)),

            OpeningHours(weekday=1, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=1, opens_at=time(15, 0), closes_at=time(18, 0)),

            OpeningHours(weekday=2, opens_at=time(10, 0), closes_at=time(12, 0)),

            OpeningHours(weekday=3, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=3, opens_at=time(15, 0), closes_at=time(18, 0)),

            OpeningHours(weekday=4, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=4, opens_at=time(15, 0), closes_at=time(18, 0)),

            OpeningHours(weekday=5, opens_at=time(10, 0), closes_at=time(12, 0))
        ]
    ),


    # Karlsruhe

    VeterinaryPractice(
        name="Kleintierzentrum Arndt",
        street="Bergwaldstraße",
        house_number="30",
        postal_code="76227",
        city="Karlsruhe",
        latitude=48.99272,
        longitude=8.4785,
        phone="+4972175088610",
        emergency_phone="+4972175088610",
        email="info@kleintierzentrum-durlach.de",
        website="https://tierarzt-karlsruhe-durlach.de/",
        last_verified_at=verified_at,
        opening_hours=[
            OpeningHours(weekday=0, opens_at=time(8, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=0, opens_at=time(13, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=1, opens_at=time(8, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=1, opens_at=time(13, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=2, opens_at=time(8, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=2, opens_at=time(13, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=3, opens_at=time(8, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=3, opens_at=time(13, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=4, opens_at=time(8, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=4, opens_at=time(13, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=5, opens_at=time(9, 0), closes_at=time(12, 0))
        ]
    ),

    VeterinaryPractice(
        name="AniCura Kleintierspezialisten Karlsruhe",
        street="Hoffstraße",
        house_number="6",
        postal_code="76133",
        city="Karlsruhe",
        latitude=49.0127932,
        longitude=8.3866323,
        phone="+49721848485",
        emergency_phone="+49724477040",
        email="info.karlsruhe@anicura.de",
        website="https://www.anicura.de/standorte/karlsruhe/",
        last_verified_at=verified_at,
        opening_hours=[
            OpeningHours(weekday=0, opens_at=time(9, 0), closes_at=time(18, 0)),
            OpeningHours(weekday=1, opens_at=time(9, 0), closes_at=time(18, 0)),
            OpeningHours(weekday=2, opens_at=time(9, 0), closes_at=time(18, 0)),
            OpeningHours(weekday=3, opens_at=time(9, 0), closes_at=time(18, 0)),
            OpeningHours(weekday=4, opens_at=time(9, 0), closes_at=time(18, 0))
        ]
    ),

    VeterinaryPractice(
        name="AniCura Kleintierzentrum Weingarten",
        street="Am Eisweiher",
        house_number="11",
        postal_code="76356",
        city="Weingarten",
        latitude=49.0576902,
        longitude=8.5168198,
        phone="+49724477040",
        emergency_phone="+49724477040",
        email="weingarten@anicura.de",
        website="https://www.anicura.de/standorte/weingarten/",
        last_verified_at=verified_at,
        opening_hours=[
            OpeningHours(weekday=0, opens_at=time(8, 0), closes_at=time(19, 0)),
            OpeningHours(weekday=1, opens_at=time(8, 0), closes_at=time(19, 0)),
            OpeningHours(weekday=2, opens_at=time(8, 0), closes_at=time(19, 0)),
            OpeningHours(weekday=3, opens_at=time(8, 0), closes_at=time(19, 0)),
            OpeningHours(weekday=4, opens_at=time(8, 0), closes_at=time(19, 0))
        ]
    ),

    VeterinaryPractice(
        name="Kleintierpraxis Brand",
        street="Kaiserallee",
        house_number="139",
        postal_code="76185",
        city="Karlsruhe",
        latitude=49.01113,
        longitude=8.36636,
        phone="+49721558444",
        emergency_phone="+49721495566",
        email="info@kleintierpraxis-brand.de",
        website="https://kleintierpraxis-brand.de/",
        last_verified_at=verified_at,
        opening_hours=[
            OpeningHours(weekday=0, opens_at=time(9, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=0, opens_at=time(16, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=1, opens_at=time(9, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=1, opens_at=time(16, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=2, opens_at=time(9, 0), closes_at=time(12, 0)),

            OpeningHours(weekday=3, opens_at=time(9, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=3, opens_at=time(16, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=4, opens_at=time(9, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=4, opens_at=time(16, 0), closes_at=time(19, 0))
        ]
    ),


    # Ettlingen

    VeterinaryPractice(
        name="Kleintierklinik Ettlingen",
        street="Hertzstraße",
        house_number="25",
        postal_code="76275",
        city="Ettlingen",
        latitude=48.93978,
        longitude=8.38274,
        phone="+49724377977",
        emergency_phone="+49724377977",
        email="info@kleintierklinik-ettlingen.de",
        website="https://www.kleintierklinik-ettlingen.de/",
        last_verified_at=verified_at,
        opening_hours=[
            OpeningHours(weekday=0, opens_at=time(8, 0), closes_at=time(19, 0)),
            OpeningHours(weekday=1, opens_at=time(8, 0), closes_at=time(19, 0)),
            OpeningHours(weekday=2, opens_at=time(8, 0), closes_at=time(19, 0)),
            OpeningHours(weekday=3, opens_at=time(8, 0), closes_at=time(19, 0)),
            OpeningHours(weekday=4, opens_at=time(8, 0), closes_at=time(19, 0))
        ],
        emergency_duty=[
            EmergencyDuty(
                is_permanent=True,
                source="Offizielle Website: 24h-Notdienst, 365 Tage",
                last_verified_at=verified_at,
                verification_status="bestätigt"
            )
        ]
    ),


    # Ludwigsburg

    VeterinaryPractice(
        name="Kleintierklinik Ludwigsburg-Oßweil",
        street="Karl-Heinrich-Käferle-Straße",
        house_number="2",
        postal_code="71640",
        city="Ludwigsburg",
        latitude=48.89126,
        longitude=9.23431,
        phone="+4971412999030",
        website="https://www.kleintierklinik-lb.de/",
        last_verified_at=verified_at,
        opening_hours=[
            OpeningHours(weekday=0, opens_at=time(7, 0), closes_at=time(20, 0)),
            OpeningHours(weekday=1, opens_at=time(7, 0), closes_at=time(20, 0)),
            OpeningHours(weekday=2, opens_at=time(7, 0), closes_at=time(20, 0)),
            OpeningHours(weekday=3, opens_at=time(7, 0), closes_at=time(20, 0)),
            OpeningHours(weekday=4, opens_at=time(7, 0), closes_at=time(20, 0))
        ],
        emergency_duty=[
            EmergencyDuty(
                is_permanent=True,
                source="Offizielle Website: 24h-Notdienst, 365 Tage",
                last_verified_at=verified_at,
                verification_status="bestätigt"
            )
        ]
    ),


    # Stuttgart

    VeterinaryPractice(
        name="AniCura Stuttgart",
        street="Hermann-Fein-Straße",
        house_number="15",
        postal_code="70599",
        city="Stuttgart",
        latitude=48.6978536,
        longitude=9.2183669,
        phone="+49711637380",
        emergency_phone="+49711637380",
        email="stuttgart@anicura.de",
        website="https://www.anicura.de/standorte/tierklinik-stuttgart/",
        last_verified_at=verified_at,
        opening_hours=[
            OpeningHours(weekday=0, opens_at=time(8, 0), closes_at=time(18, 0)),
            OpeningHours(weekday=1, opens_at=time(8, 0), closes_at=time(18, 0)),
            OpeningHours(weekday=2, opens_at=time(8, 0), closes_at=time(18, 0)),
            OpeningHours(weekday=3, opens_at=time(8, 0), closes_at=time(18, 0)),
            OpeningHours(weekday=4, opens_at=time(8, 0), closes_at=time(18, 0))
        ],
        emergency_duty=[
            EmergencyDuty(
                is_permanent=True,
                source="Offizielle Website: täglicher 24h-Notdienst",
                last_verified_at=verified_at,
                verification_status="bestätigt"
            )
        ]
    ),


    # Neubulach

    VeterinaryPractice(
        name="Schwarzwald-Tierklinik GmbH – Kleintierpraxis",
        street="Bühlstraße",
        house_number="5-7",
        postal_code="75387",
        city="Neubulach",
        latitude=48.663249,
        longitude=8.683637,
        phone="+49705396910",
        email="info@schwarzwald-tierklinik.de",
        website="https://www.schwarzwald-tierklinik-neubulach.de/",
        last_verified_at=verified_at,
        opening_hours=[
            OpeningHours(weekday=0, opens_at=time(14, 30), closes_at=time(18, 0)),
            OpeningHours(weekday=1, opens_at=time(14, 30), closes_at=time(18, 0)),
            OpeningHours(weekday=2, opens_at=time(14, 30), closes_at=time(18, 0)),
            OpeningHours(weekday=3, opens_at=time(14, 30), closes_at=time(18, 0)),

            OpeningHours(weekday=4, opens_at=time(9, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=4, opens_at=time(14, 30), closes_at=time(18, 0))
        ]
    ),


    # Gaggenau

    VeterinaryPractice(
        name="Tierklinik am Scheibenberg",
        street="Landstraße",
        house_number="81",
        postal_code="76571",
        city="Gaggenau",
        latitude=48.77946,
        longitude=8.34442,
        phone="+4972243396",
        emergency_phone="+4972243396",
        email="tkg2@web.de",
        website="https://www.tierklinik-scheibenberg.de/",
        last_verified_at=verified_at,
        opening_hours=[
            OpeningHours(weekday=0, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=0, opens_at=time(16, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=1, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=1, opens_at=time(16, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=2, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=2, opens_at=time(16, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=3, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=3, opens_at=time(16, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=4, opens_at=time(10, 0), closes_at=time(12, 0)),
            OpeningHours(weekday=4, opens_at=time(16, 0), closes_at=time(19, 0)),

            OpeningHours(weekday=5, opens_at=time(10, 0), closes_at=time(12, 0))
        ]
    )

]

practices.extend(additional_practices)


with Session(engine) as session:
    dog = session.scalar(select(Species).where(Species.name == "Hund"))
    cat = session.scalar(select(Species).where(Species.name == "Katze"))

    if dog is None:
        dog = Species(name="Hund")
        session.add(dog)

    if cat is None:
        cat = Species(name="Katze")
        session.add(cat)

    session.flush()

    for practice in practices:
        practice.practice_species = [
            PracticeSpecies(species=dog),
            PracticeSpecies(species=cat),
        ]

    session.add_all(practices)
    session.commit()

print(f"{len(practices)} Tierarztpraxen und -kliniken wurden eingefügt.")
