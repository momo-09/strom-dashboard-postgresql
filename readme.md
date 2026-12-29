# Strom in Deutschland 2025: SQL-Dashboard

Wann ist Strom an der Börse billig, und warum? Dieses Projekt lädt offene Strommarktdaten in eine PostgreSQL-Datenbank, wertet sie mit SQL aus und zeigt die Ergebnisse in einem interaktiven Dashboard.

![Dashboard](docs/screenshot.png)

## Wichtigste Erkenntnisse

- **Mehr Wind und Sonne, billigerer Strom:** Der mittlere Börsenpreis fällt von 131,00 €/MWh (unter 10.000 MWh Wind- und Solarstrom pro Stunde) auf 3,24 €/MWh (ab 50.000 MWh).
- **Die Sonne formt den Tag:** Um 13 Uhr kostet Strom im Sommer im Schnitt 13,62 €/MWh, im Winter 103,12 €/MWh. Nachts um 3 Uhr sind die Preise fast gleich (83,22 und 84,14 €/MWh).
- **Entscheidend ist, was übrig bleibt:** Der Preis hängt stärker mit der Residuallast zusammen, also Verbrauch minus Wind und Sonne (Korrelation 0,88), als mit Wind und Sonne allein (−0,71).
- **Am Wochenende wird weniger verbraucht:** samstags rund 14 % und sonntags rund 18 % weniger als im Schnitt von Montag bis Freitag. Die zehn billigsten Stunden des Jahres lagen alle an Wochenenden oder Feiertagen.

## Aufbau

SMARD (CSV) → Python/pandas (bereinigen) → PostgreSQL (speichern, auswerten) → Streamlit (anzeigen)

| Datei | Aufgabe |
|---|---|
| `einlesen.py`, `erzeugung.py`, `verbrauch.py` | bereinigen die Rohdaten |
| `sql/tabellen.sql` | legt die drei Tabellen an |
| `sql/` (übrige Dateien) | Analyse-Abfragen |
| `app.py` | Dashboard |

## Worauf ich bei den Daten geachtet habe

- **Deutsches Zahlenformat:** Dezimalkomma, Tausenderpunkt und `-` für fehlende Werte werden beim Einlesen umgewandelt.
- **Zeitumstellung:** Im März fehlt eine Stunde, im Oktober gibt es eine doppelt. Deshalb sind alle Zeiten in UTC gespeichert und werden erst in den Abfragen in deutsche Zeit umgerechnet. So ist jeder Zeitpunkt eindeutig und kann Primärschlüssel sein.
- **Kontrolle:** Jede Tabelle hat genau 8.760 Zeilen, eine pro Stunde des Jahres.

## Selbst starten

Voraussetzungen: Docker und Python ab Version 3.12.

**1. Datenbank starten**

```bash
docker run -d --name strom-db \
  -e POSTGRES_PASSWORD=strom \
  -e POSTGRES_DB=strom \
  -p 127.0.0.1:5433:5432 \
  -v strom-daten:/var/lib/postgresql \
  postgres:18
```

**2. Python-Umgebung einrichten**

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

**3. Daten bereinigen und laden**

```bash
python einlesen.py
python erzeugung.py
python verbrauch.py

docker exec -i strom-db psql -U postgres -d strom < sql/tabellen.sql

for tabelle in preise erzeugung verbrauch; do
  docker exec -i strom-db psql -U postgres -d strom \
    -c "COPY $tabelle FROM STDIN WITH (FORMAT csv, HEADER true)" \
    < data/${tabelle}_sauber.csv
done
```

**4. Zugangsdaten eintragen und Dashboard starten**

Eine Datei `.env` mit dieser Zeile anlegen:

```
DATABASE_URL=postgresql+psycopg://postgres:strom@127.0.0.1:5433/strom
```

```bash
python -m streamlit run app.py
```

## Grenzen

- Die Auswertung umfasst nur das Jahr 2025.
- Eine Korrelation beweist keine Ursache. Auch Brennstoffpreise und der Stromhandel mit Nachbarländern beeinflussen den Preis, sind hier aber nicht enthalten.
- Die Preise gelten für das gemeinsame Marktgebiet Deutschland/Luxemburg, Erzeugung und Verbrauch nur für Deutschland.

## Datenquelle

Bundesnetzagentur | [SMARD.de](https://www.smard.de), Lizenz [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de). Die Daten wurden bereinigt und ausgewertet.
