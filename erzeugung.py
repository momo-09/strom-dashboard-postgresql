import pandas as pd

df = pd.read_csv(
    "data/erzeugung_2025.csv",
    sep=";",
    decimal=",",
    thousands=".",
    na_values="-",
)

df["Datum von"] = pd.to_datetime(df["Datum von"], format="%d.%m.%Y %H:%M")
berlin = df["Datum von"].dt.tz_localize("Europe/Berlin", ambiguous="infer")
df["zeit_utc"] = berlin.dt.tz_convert("UTC")

sauber = df.rename(columns={
    "Wind Offshore [MWh] Berechnete Auflösungen": "wind_offshore_mwh",
    "Wind Onshore [MWh] Berechnete Auflösungen": "wind_onshore_mwh",
    "Photovoltaik [MWh] Berechnete Auflösungen": "photovoltaik_mwh",
})
sauber = sauber[["zeit_utc", "wind_offshore_mwh", "wind_onshore_mwh", "photovoltaik_mwh"]]

print(sauber.shape)
print(sauber.dtypes)
print(sauber.isna().sum())
print(sauber.describe())

sauber.to_csv("data/erzeugung_sauber.csv", index=False)