
    import pandas as pd
    import matplotlib.pyplot as plt
    import os

    # Grafiklerin kaydedileceği klasör
    os.makedirs("grafiken", exist_ok=True)

    # Bereinigte Daten einlesen
    df = pd.read_csv("data/sales_bereinigt.csv", encoding="utf-8")

    # Jahreszeiten festlegen
    reihenfolge = ["Frühling", "Sommer", "Herbst", "Winter"]

    # Jahreszeit zuordnen
    jahreszeit_zuordnung = {
        12: "Winter", 1: "Winter", 2: "Winter",
        3: "Frühling", 4: "Frühling", 5: "Frühling",
        6: "Sommer", 7: "Sommer", 8: "Sommer",
        9: "Herbst", 10: "Herbst", 11: "Herbst"
    }

    df["JAHRESZEIT"] = df["MONTH_ID"].map(jahreszeit_zuordnung)


    # 1. Umsatz nach Jahreszeit


    saison = df.groupby("JAHRESZEIT")["SALES"].sum()
    saison = saison.reindex(reihenfolge)

    plt.figure(figsize=(9, 5))
    saison.plot(kind="bar")
    plt.title("Umsatz nach Jahreszeit (2003–2004)")
    plt.xlabel("Jahreszeit")
    plt.ylabel("Umsatz")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("grafiken/01_umsatz_jahreszeit.png", dpi=300)
    plt.close()

    # 2. Umsatz nach Produktlinie


    produkt = df.groupby("PRODUCTLINE")["SALES"].sum()
    produkt = produkt.sort_values(ascending=False)

    plt.figure(figsize=(10, 5))
    produkt.plot(kind="bar")
    plt.title("Umsatz nach Produktlinie (2003–2004)")
    plt.xlabel("Produktlinie")
    plt.ylabel("Umsatz")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig("grafiken/02_umsatz_produktlinie.png", dpi=300)
    plt.close()


    # 3. Monatliche Umsatzentwicklung


    monat = df.groupby(["YEAR_ID", "MONTH_ID"])["SALES"].sum().reset_index()

    plt.figure(figsize=(11, 5))

    for jahr in sorted(monat["YEAR_ID"].unique()):
        daten = monat[monat["YEAR_ID"] == jahr]
        plt.plot(
            daten["MONTH_ID"],
            daten["SALES"],
            marker="o",
            label=str(jahr)
        )

    plt.title("Monatliche Umsatzentwicklung")
    plt.xlabel("Monat")
    plt.ylabel("Umsatz")
    plt.xticks(range(1, 13))
    plt.legend(title="Jahr")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("grafiken/03_monatliche_entwicklung.png", dpi=300)
    plt.close()


    # 4. Jahresvergleich

    jahresumsatz = df.groupby("YEAR_ID")["SALES"].sum()

    plt.figure(figsize=(8, 5))
    jahresumsatz.plot(kind="bar")
    plt.title("Umsatzvergleich 2003–2004")
    plt.xlabel("Jahr")
    plt.ylabel("Gesamtumsatz")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("grafiken/04_jahresvergleich.png", dpi=300)
    plt.close()

    print("Alle Grafiken wurden erfolgreich erstellt!")
