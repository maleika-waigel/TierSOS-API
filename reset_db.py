# Löscht die bestehende Datenbank tiersos vollständig und erstellt sie neu.
# Achtung: Alle darin gespeicherten Daten gehen dabei verloren.

from sqlalchemy import create_engine, text
from database import url_object


admin_url = url_object.set(database="postgres")
admin_engine = create_engine(admin_url, isolation_level="AUTOCOMMIT")

with admin_engine.connect() as connection:
    connection.execute(text("DROP DATABASE IF EXISTS tiersos"))
    connection.execute(text("CREATE DATABASE tiersos"))

admin_engine.dispose()

print("Datenbank TierSOS neu erstellt.")
