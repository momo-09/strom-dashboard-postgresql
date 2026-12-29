import pandas as pd

df = pd.read_csv(
    "data/preise_2025.csv",
    sep=";",
    decimal=",",
    na_values="-",
)

df["Datum von"] = pd.to_datetime(df["Datum von"], format="%d.%m.%Y %H:%M")

preis = df["Deutschland/Luxemburg [€/MWh] Berechnete Auflösungen"]
berlin = df["Datum von"].dt.tz_localize("Europe/Berlin", ambiguous="infer")
df["zeit_utc"] = berlin.dt.tz_convert("UTC")

sauber = df[["zeit_utc", "Deutschland/Luxemburg [€/MWh] Berechnete Auflösungen"]]
sauber = sauber.rename(columns={
    "Deutschland/Luxemburg [€/MWh] Berechnete Auflösungen": "preis_eur_mwh",
})

print(sauber.head(3))
print(sauber.isna().sum())

sauber.to_csv("data/preise_sauber.csv", index=False)