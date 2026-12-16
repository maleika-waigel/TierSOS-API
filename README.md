# TierSOS API

## Projektbeschreibung

TierSOS ist eine REST-API zur Suche nach Tierarztpraxen und tierärztlichen Notdiensten im Raum Enzkreis und Pforzheim.

Gerade wenn ein Tier medizinische Hilfe benötigt, kann die Suche nach einer geöffneten Tierarztpraxis oder einem zuständigen Notdienst viel Zeit und Nerven kosten. Informationen sind häufig auf verschiedenen Webseiten verteilt und nicht immer aktuell.

TierSOS soll Tierhaltern diese Suche erleichtern und eine zentrale Anlaufstelle bieten, um schnell herauszufinden, welche Tierarztpraxen geöffnet haben oder wo aktuell ein Notdienst verfügbar ist.

Ziel ist es, Tierhaltern in einer ohnehin stressigen Situation die Orientierung zu erleichtern und ihnen zu helfen, möglichst schnell die passende Anlaufstelle für ihr Tier zu finden.

Die API ermöglicht sowohl eine anonyme Praxissuche als auch die Registrierung und Anmeldung von Benutzern. Angemeldete Benutzer können Tierarztpraxen als Favoriten speichern.

## Technologien

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- JWT (JSON Web Tokens)
- pwdlib (Passwort-Hashing)

## Projektstruktur

```text
TierSOS-API/
├── repositories/
│   └── users_repository.py
├── routes/
│   ├── __init__.py
│   ├── admin.py
│   ├── users.py
│   └── vets.py
├── schemas/
│   ├── __init__.py
│   ├── admin.py
│   ├── users.py
│   └── vets.py
├── services/
│   └── users_service.py
├── .env                # lokal, nicht committet
├── .gitignore
├── app.py
├── check_db.py
├── check_practices.py
├── create_test_user.py
├── database.py
├── init_db.py
├── insert_data.py
├── models.py
├── README.md
├── requirements.txt
└── reset_db.py
```

## Voraussetzungen

- Python
- PostgreSQL
- Git

## Installation

Repository klonen:

```bash
git clone https://github.com/maleika-waigel/TierSOS-API.git
```

Virtuelle Umgebung erstellen und aktivieren:

```bash
python -m venv .venv
source .venv/bin/activate
```

Abhängigkeiten installieren:

```bash
pip install -r requirements.txt
```

## Umgebungsvariablen

Im Hauptverzeichnis muss eine `.env`-Datei erstellt werden. Sie enthält die Zugangsdaten zur PostgreSQL-Datenbank sowie den geheimen Schlüssel für die JWT-Authentifizierung.

Folgende Variablen müssen definiert werden:

```env
DB_USER=...
DB_PASSWORD=...
DB_HOST=localhost
DB_PORT=5432
DB_NAME=...
JWT_KEY=...
```

Die Werte müssen entsprechend der lokalen PostgreSQL-Konfiguration angepasst werden.

**Wichtig:** Die `.env`-Datei enthält vertrauliche Zugangsdaten und darf nicht in das Git-Repository hochgeladen werden. Sie ist deshalb in der `.gitignore` eingetragen.

## Datenbank einrichten

Nachdem PostgreSQL installiert und die `.env`-Datei konfiguriert wurde, können die Datenbanktabellen angelegt und mit Beispieldaten befüllt werden.

**1. Datenbanktabellen erstellen**

```bash
python init_db.py
```

**2. Beispieldaten einfügen**

```bash
python insert_data.py
```

**3. Datenbank überprüfen**

```bash
python check_db.py
```

Dieses Skript gibt alle vorhandenen Tabellen der PostgreSQL-Datenbank aus.

**Weitere Hilfsskripte:**

- `check_practices.py`: Überprüfung der gespeicherten Tierarztpraxen.
- `create_test_user.py`: Erstellt einen Testbenutzer für die Authentifizierung.
- `reset_db.py`: Setzt die Datenbank zurück. Achtung: Dabei werden vorhandene Tabellen und Daten gelöscht.

## API starten

Die Anwendung kann lokal gestartet werden mit:

```bash
uvicorn app:app --reload
```

Die interaktive API-Dokumentation ist anschließend erreichbar unter:

http://127.0.0.1:8000/docs

## API-Funktionen

- Suche nach Tierarztpraxen anhand des Standorts
- Filterung nach Tierarten
- Filterung nach Tierarten
- Anzeige aktuell verfügbarer Praxen und aktiver Notdienste
- Anzeige von Praxisdetails, Öffnungszeiten und Notdienstinformationen
- Registrierung und Anmeldung von Benutzern
- JWT-basierte Authentifizierung
- Abruf des eigenen Benutzerprofils
- Verwaltung von Favoriten
- Administrative Verwaltung von Tierarztpraxen

## Projektstatus

TierSOS befindet sich in der Entwicklung. Der aktuelle Funktionsumfang konzentriert sich auf die Backend-API und die grundlegenden Funktionen der Praxissuche und Benutzerverwaltung.


<br><br><br><br>


> TierSOS ist ein eigenständiges, nicht kommerzielles Portfolio- und Lernprojekt im Rahmen meiner Backend-Weiterbildung. Es besteht keine Verbindung zu anderen Angeboten oder Unternehmen mit ähnlichen Namen.