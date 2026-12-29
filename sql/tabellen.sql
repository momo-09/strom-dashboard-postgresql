-- Legt die drei Tabellen an. Alle Zeiten sind eindeutige Zeitpunkte (UTC).
CREATE TABLE preise (
    zeit_utc       TIMESTAMPTZ   PRIMARY KEY,
    preis_eur_mwh  NUMERIC(8, 2) NOT NULL
);

CREATE TABLE erzeugung (
    zeit_utc           TIMESTAMPTZ   PRIMARY KEY,
    wind_offshore_mwh  NUMERIC(8, 2) NOT NULL,
    wind_onshore_mwh   NUMERIC(8, 2) NOT NULL,
    photovoltaik_mwh   NUMERIC(8, 2) NOT NULL
);

CREATE TABLE verbrauch (
    zeit_utc      TIMESTAMPTZ   PRIMARY KEY,
    netzlast_mwh  NUMERIC(8, 2) NOT NULL
);
