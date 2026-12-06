# 📊 Verkaufsdaten-Analyse

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![matplotlib](https://img.shields.io/badge/matplotlib-11557c)

> Analyse eines Verkaufsdatensatzes mit Python: Datenbereinigung, saisonale Auswertung, Visualisierung und ein einfaches Regressionsmodell.

*English summary: Analysis of a sales dataset in Python: data cleaning, seasonal revenue analysis, visualization and a simple regression model.*

---

## 🎯 Ziel

Saisonale Umsatzmuster erkennen und zeigen, welche Produktlinien zu welcher Jahreszeit den meisten Umsatz bringen.

## 🔄 Ablauf

```mermaid
flowchart LR
    A[(Rohdaten<br/>CSV)] --> B[Bereinigung<br/>bereinigung.py]
    B --> C[Analyse<br/>analyst.py]
    B --> D[Regression<br/>r2_test.py]
    B --> E[Visualisierung<br/>visualisierung.py]
    E --> F[Diagramme<br/>grafiken/]
```

## 📁 Daten

| | |
|---|---|
| **Quelle** | Kaggle: „Sample Sales Data" (`sales_data_sample.csv`) |
| **Zeitraum** | 2003–2004 (2005 enthält nur Januar bis Mai und wird ausgeschlossen) |
| **Hinweis** | Die Datei liegt nicht im Repository. Bitte herunterladen und in `data/` ablegen. |

## 🧹 1. Bereinigung

| Schritt | Beschreibung |
|---|---|
| Duplikate | Doppelte Zeilen entfernt |
| Fehlende Werte | Zeilen mit Lücken in den wichtigen Spalten entfernt |
| Plausibilität | Menge, Preis und Umsatz müssen größer als 0 sein |
| Textbereinigung | Leerzeichen in `PRODUCTLINE` entfernt |
| Zeitraum | Beschränkung auf 2003–2004 |
| Rechenprobe | Abweichung zwischen `SALES` und `Menge × Preis` geprüft |

Nach jedem Schritt wird die Zeilenzahl protokolliert. Das Ergebnis wird als `data/sales_bereinigt.csv` gespeichert.

## 🔍 2. Analyse

- Jahreszeit aus dem Monat abgeleitet (Frühling, Sommer, Herbst, Winter)
- Umsatz, Menge und Anzahl der Aufträge je Jahreszeit
- Pivot-Tabelle: Umsatz nach Produktlinie und Jahreszeit
- Umsatz je Jahr und Monat

## 📈 3. Regression

Lineare Regression mit `QUANTITYORDERED` und `PRICEEACH` als Merkmalen und `SALES` als Zielgröße (80 % Training, 20 % Test).

> ⚠️ **Hinweis:** `SALES` ist rechnerisch `Menge × Preis`. Das hohe R² ist daher erwartbar. Das Modell dient als Konsistenzprüfung der Daten und nicht als Prognosemodell.

## 🖼️ 4. Ergebnisse

### Umsatz nach Jahreszeit
![Umsatz nach Jahreszeit](grafiken/01_umsatz_jahreszeit.png)

### Umsatz nach Produktlinie
![Umsatz nach Produktlinie](grafiken/02_umsatz_produktlinie.png)

### Monatliche Umsatzentwicklung
![Monatliche Entwicklung](grafiken/03_monatliche_entwicklung.png)

### Jahresvergleich 2003 vs. 2004
![Jahresvergleich](grafiken/04_jahresvergleich.png)

## ▶️ Ausführen

```bash
pip install -r requirements.txt
python main.py
```

Voraussetzung: `data/sales_data_sample.csv` ist vorhanden.

## 📂 Projektstruktur

```
├── main.py              # führt alle Skripte nacheinander aus
├── bereinigung.py       # Datenbereinigung
├── analyst.py           # Auswertungen
├── r2_test.py           # lineare Regression
├── visualisierung.py    # erstellt die Diagramme
├── requirements.txt
├── data/                # sales_data_sample.csv
└── grafiken/            # erzeugte Diagramme
```

## 🚀 Mögliche Erweiterungen

- Dashboard in Power BI auf Basis der bereinigten Daten
- Aussagekräftigeres Modell mit weiteren Merkmalen (z. B. Produktlinie, Land, Auftragsgröße)
- Statistische Tests für die saisonalen Unterschiede
