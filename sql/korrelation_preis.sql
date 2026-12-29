-- Hängt der Preis stärker an Wind und Sonne oder an der Residuallast?
SELECT
    ROUND(CORR(p.preis_eur_mwh,
        e.wind_onshore_mwh + e.wind_offshore_mwh + e.photovoltaik_mwh
    )::numeric, 2) AS korr_wind_sonne,
    ROUND(CORR(p.preis_eur_mwh,
        v.netzlast_mwh - (e.wind_onshore_mwh + e.wind_offshore_mwh + e.photovoltaik_mwh)
    )::numeric, 2) AS korr_residuallast
FROM preise AS p
JOIN erzeugung AS e ON p.zeit_utc = e.zeit_utc
JOIN verbrauch AS v ON p.zeit_utc = v.zeit_utc;