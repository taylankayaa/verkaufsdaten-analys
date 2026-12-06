
import pandas as pd

df = pd.read_csv("data/sales_data_sample.csv", encoding="cp1252", low_memory=False)
protokoll = [("Rohdaten", len(df))]

# Wichtige Spalten
spalten = ["ORDERNUMBER", "QUANTITYORDERED", "PRICEEACH", "SALES",
           "PRODUCTLINE", "YEAR_ID", "MONTH_ID"]

# 1) Doppelte Zeilen entfernen
df = df.drop_duplicates()
protokoll.append(("Nach Entfernen von Duplikaten", len(df)))

# 2) Zeilen mit fehlenden Werten in wichtigen Spalten entfernen
df = df.dropna(subset=spalten)
protokoll.append(("Nach Entfernen fehlender Werte", len(df)))

# 3) Unplausible Werte entfernen (Menge, Preis, Umsatz müssen > 0 sein)
df = df[(df[["QUANTITYORDERED", "PRICEEACH", "SALES"]] > 0).all(axis=1)]
protokoll.append(("Nach Entfernen unplausibler Werte", len(df)))

# 4) Textspalte säubern (Leerzeichen am Rand)
df["PRODUCTLINE"] = df["PRODUCTLINE"].str.strip()

# 5) Nur vollständige Jahre (2005 enthält nur Januar bis Mai)
print("Monate je Jahr:\n", df.groupby("YEAR_ID")["MONTH_ID"].nunique(), "\n")
df = df[df["YEAR_ID"].between(2003, 2004)]
protokoll.append(("Nach Beschränkung auf 2003-2004", len(df)))

# Rechenprobe (nur Prüfung, es wird nichts gelöscht)
abweichung = (df["SALES"] - df["QUANTITYORDERED"] * df["PRICEEACH"]).abs().max()
print("Größte Abweichung SALES vs. Menge x Preis:", round(abweichung, 2), "\n")

# Protokoll ausgeben und bereinigte Daten speichern
print(pd.DataFrame(protokoll, columns=["Schritt", "Zeilen"]).to_string(index=False))
df.to_csv("data/sales_bereinigt.csv", index=False, encoding="utf-8")