import pandas as pd
import streamlit as st
from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])

monate = {
    "Ganzes Jahr": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    "Sommer": [6,7,8],
    "Winter": [12,1,2],
}

st.title("Strom in Deutschland 2025")
auswahl = st.selectbox("Zeitraum", list(monate))

abfrage = text("""
SELECT
    EXTRACT(HOUR FROM zeit_utc AT TIME ZONE 'Europe/Berlin')::int AS stunde,
    AVG(preis_eur_mwh)::float AS mittlerer_preis
FROM preise
WHERE EXTRACT(MONTH FROM zeit_utc AT TIME ZONE 'Europe/Berlin') = ANY(:monate)
GROUP BY stunde
ORDER BY stunde;
""")

df = pd.read_sql(abfrage, engine, params={"monate": monate[auswahl]})

st.subheader("Mittlerer Börsenpreis pro Stunde")
st.line_chart(
    df,
    x="stunde",
    y="mittlerer_preis",
    x_label="Uhrzeit",
    y_label="Preis in €/MWh",
)
abfrage_gruppen = text("""
SELECT
    CASE
        WHEN e.wind_onshore_mwh + e.wind_offshore_mwh + e.photovoltaik_mwh < 10000 THEN '1 wenig'
        WHEN e.wind_onshore_mwh + e.wind_offshore_mwh + e.photovoltaik_mwh < 30000 THEN '2 mittel'
        WHEN e.wind_onshore_mwh + e.wind_offshore_mwh + e.photovoltaik_mwh < 50000 THEN '3 viel'
        ELSE '4 sehr viel'
    END AS wind_und_sonne,
    COUNT(*) AS stunden,
    ROUND(AVG(p.preis_eur_mwh), 2)::float AS mittlerer_preis
FROM preise AS p
JOIN erzeugung AS e ON p.zeit_utc = e.zeit_utc
GROUP BY wind_und_sonne
ORDER BY wind_und_sonne;
""")

df_gruppen = pd.read_sql(abfrage_gruppen, engine)

st.subheader("Mehr Wind und Sonne, billigerer Strom (ganzes Jahr)")
st.bar_chart(
    df_gruppen,
    x="wind_und_sonne",
    y="mittlerer_preis",
    x_label="Wind- und Solarstrom",
    y_label="Preis in €/MWh",
)
st.caption("Wind- und Solarstrom pro Stunde: wenig = unter 10.000 MWh, mittel = bis 30.000, viel = bis 50.000, sehr viel = ab 50.000")

abfrage_wochentag = text("""
SELECT
    EXTRACT(ISODOW FROM zeit_utc AT TIME ZONE 'Europe/Berlin')::text AS wochentag,
    ROUND(AVG(netzlast_mwh), 2)::float AS mittlere_netzlast
FROM verbrauch
GROUP BY wochentag
ORDER BY wochentag;
""")

df_wochentag = pd.read_sql(abfrage_wochentag, engine)

st.subheader("Am Wochenende wird weniger Strom verbraucht")
st.bar_chart(
    df_wochentag,
    x="wochentag",
    y="mittlere_netzlast",
    x_label="Wochentag (1 = Montag, 7 = Sonntag)",
    y_label="mittlere Netzlast in MWh",
)
st.caption("Quelle: Bundesnetzagentur | SMARD.de, CC BY 4.0, eigene Berechnungen")