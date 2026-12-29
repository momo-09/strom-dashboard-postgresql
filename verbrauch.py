import pandas as pd

df = pd.read_csv(
    "data/verbrauch_2025.csv",
    sep=";",
    decimal=",",
    thousands=".",
    na_values="-",
)

df["Datum von"] = pd.to_datetime(df["Datum von"], format="%d.%m.%Y %H:%M")
berlin = df["Datum von"].dt.tz_localize("Europe/Berlin", ambiguous="infer")
df["zeit_utc"] = berlin.dt.tz_convert("UTC")

sauber = df.rename(columns={
    "Netzlast [MWh] Berechnete Auflösungen": "netzlast_mwh",
})
sauber = sauber[["zeit_utc", "netzlast_mwh"]]

print(sauber.shape)
print(sauber.dtypes)
print(sauber.isna().sum())
print(sauber.describe())

sauber.to_csv("data/verbrauch_sauber.csv", index=False)