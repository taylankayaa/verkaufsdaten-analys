import pandas as pd

df = pd.read_csv("data/sales_data_sample.csv", encoding="cp1252", low_memory=False)

# Nur vollständige Jahre verwenden (2005 ist unvollständig)
df = df[df["YEAR_ID"].between(2003, 2004)]

# Jahreszeit ableiten
jahreszeit_zuordnung = {
    12: "Winter", 1: "Winter", 2: "Winter",
    3: "Frühling", 4: "Frühling", 5: "Frühling",
    6: "Sommer", 7: "Sommer", 8: "Sommer",
    9: "Herbst", 10: "Herbst", 11: "Herbst",
}
reihenfolge = ["Frühling", "Sommer", "Herbst", "Winter"]
df["JAHRESZEIT"] = pd.Categorical(
    df["MONTH_ID"].map(jahreszeit_zuordnung), categories=reihenfolge, ordered=True
)

# 1) Umsatz und Menge je Jahreszeit
jahreszeit_uebersicht = (
    df.groupby("JAHRESZEIT", observed=True)
    .agg(
        gesamtumsatz=("SALES", "sum"),
        gesamtmenge=("QUANTITYORDERED", "sum"),
        auftragspositionen=("ORDERNUMBER", "count"),
        anzahl_auftraege=("ORDERNUMBER", "nunique"),
    )
)
print("Übersicht nach Jahreszeit (2003-2004):\n", jahreszeit_uebersicht)

# 2) Produktlinie x Jahreszeit
produktlinie_jahreszeit = pd.pivot_table(
    df,
    values="SALES",
    index="PRODUCTLINE",
    columns="JAHRESZEIT",
    aggfunc="sum",
    observed=True,
)
print("\nUmsatz Produktlinie x Jahreszeit:\n", produktlinie_jahreszeit)

# 3) Jahr x Monat
monatstrend = df.groupby(["YEAR_ID", "MONTH_ID"])["SALES"].sum().unstack()
print("\nUmsatz Jahr x Monat:\n", monatstrend)