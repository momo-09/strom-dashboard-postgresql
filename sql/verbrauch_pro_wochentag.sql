SELECT
    EXTRACT(ISODOW FROM zeit_utc AT TIME ZONE 'Europe/Berlin') AS wochentag,
    ROUND(AVG(netzlast_mwh), 2) AS mittlerer_netzlast
FROM verbrauch
GROUP BY wochentag
ORDER BY wochentag;