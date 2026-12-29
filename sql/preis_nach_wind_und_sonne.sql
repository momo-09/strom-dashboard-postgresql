-- Wie verändert sich der mittlere Preis mit der Menge an Wind- und Solarstrom?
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