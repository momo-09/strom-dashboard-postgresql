-- Mittlerer Strompreis pro Stunde im Winter (Dez, Jan, Feb)
SELECT
    EXTRACT(HOUR FROM zeit_utc AT TIME ZONE 'Europe/Berlin') AS stunde,
    ROUND(AVG(preis_eur_mwh), 2) AS mittlerer_preis
FROM preise
WHERE EXTRACT(MONTH FROM zeit_utc AT TIME ZONE 'Europe/Berlin') IN (12, 1, 2)
GROUP BY stunde
ORDER BY stunde;
--Sommer preise
SELECT
    EXTRACT(HOUR FROM zeit_utc AT TIME ZONE 'Europe/Berlin') AS stunde,
    ROUND(AVG(preis_eur_mwh), 2) AS mittlerer_preis
FROM preise
WHERE EXTRACT(MONTH FROM zeit_utc AT TIME ZONE 'Europe/Berlin') IN (6, 7, 8)
GROUP BY stunde
ORDER BY stunde;