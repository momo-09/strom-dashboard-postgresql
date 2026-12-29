-- An welchen Wochentagen wird am meisten und am wenigsten Strom verbraucht?
SELECT
    EXTRACT(ISODOW FROM zeit_utc AT TIME ZONE 'Europe/Berlin') AS wochentag,
    ROUND(AVG(netzlast_mwh), 2) AS mittlere_netzlast
FROM verbrauch
GROUP BY wochentag
ORDER BY wochentag;
