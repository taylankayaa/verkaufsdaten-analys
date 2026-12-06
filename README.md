# verkaufsdaten-analys
Analyse von Verkaufsdaten mit Python: Bereinigung, saisonale Auswertung, Visualisierung und Regression
# Verkaufsdaten-Analyse mit Python

Analyse eines Verkaufsdatensatzes mit Python: Datenbereinigung, saisonale Auswertung, Visualisierung und ein einfaches Regressionsmodell.

## Ziel

Saisonale Umsatzmuster erkennen und zeigen, welche Produktlinien zu welcher Jahreszeit den meisten Umsatz bringen.

## Datenquelle

Kaggle-Datensatz **„Sample Sales Data"** (`sales_data_sample.csv`).
Die Datei liegt nicht im Repository. Bitte herunterladen und im Ordner `data/` ablegen.

Betrachtet werden nur die vollständigen Jahre **2003 und 2004**, da 2005 nur die Monate Januar bis Mai enthält.

## Projektstruktur

```
├── main.py              # führt alle Skripte nacheinander aus
├── bereinigung.py       # Datenbereinigung
├── analyst.py           # Auswertungen (Jahreszeit, Produktlinie, Monat)
├── r2_test.py           # lineare Regression
├── visualisierung.py    # erstellt die Diagramme
├── requirements.txt
├── data/                # hier liegt sales_data_sample.csv
└── grafiken/            # erzeugte Diagramme
```

## Vorgehen

### 1. Bereinigung (`bereinigung.py`)
- Doppelte Zeilen entfernt
- Zeilen mit fehlenden Werten in den wichtigen Spalten entfernt
- Unplausible Werte entfernt (Menge, Preis und Umsatz müssen größer als 0 sein)
- Textspalte `PRODUCTLINE` von Leerzeichen am Rand befreit
- Beschränkung auf 2003–2004
- Plausibilitätsprüfung: Abweichung zwischen `SALES` und `Menge × Preis`
- Protokoll der Zeilenzahl nach jedem Schritt
- Ergebnis wird als `data/sales_bereinigt.csv` gespeichert

### 2. Analyse (`analyst.py`)
- Jahreszeit aus dem Monat abgeleitet (Frühling, Sommer, Herbst, Winter)
- Umsatz, Menge und Anzahl der Aufträge je Jahreszeit
- Pivot-Tabelle: Umsatz nach Produktlinie und Jahreszeit
- Umsatz je Jahr und Monat

### 3. Regression (`r2_test.py`)
- Lineare Regression mit `QUANTITYORDERED` und `PRICEEACH` als Merkmalen, `SALES` als Zielgröße
- 80 % Training, 20 % Test (`random_state=42`)
- Ausgabe von R² (Training und Test), Koeffizienten und Achsenabschnitt

> **Hinweis:** `SALES` ist rechnerisch `Menge × Preis`. Das hohe R² ist daher erwartbar. Das Modell dient als Konsistenzprüfung der Daten und nicht als Prognosemodell.

### 4. Visualisierung (`visualisierung.py`)
Vier Diagramme im Ordner `grafiken/`:
1. Umsatz nach Jahreszeit
2. Umsatz nach Produktlinie
3. Monatliche Umsatzentwicklung (2003 vs. 2004)
4. Jahresvergleich

## Ergebnisse

> Die Werte bitte aus der Ausgabe von `python main.py` übernehmen.

- **Bereinigung:** [Rohdaten] Zeilen → [nach Bereinigung] Zeilen
- **Umsatzstärkste Jahreszeit:** [ ... ]
- **Umsatzstärkste Produktlinie:** [ ... ]
- **Jahresvergleich 2003 vs. 2004:** [ ... ]
- **Regression:** R² Training [ ... ], R² Test [ ... ]

![Umsatz nach Jahreszeit](grafiken/01_umsatz_jahreszeit.png)
![Umsatz nach Produktlinie](grafiken/02_umsatz_produktlinie.png)
![Monatliche Entwicklung](grafiken/03_monatliche_entwicklung.png)
![Jahresvergleich](grafiken/04_jahresvergleich.png)

## Ausführen

```bash
pip install -r requirements.txt
python main.py
```

Voraussetzung: `data/sales_data_sample.csv` ist vorhanden.

## Verwendete Technologien

Python, pandas, matplotlib, scikit-learn

## Mögliche Erweiterungen

- Dashboard in Power BI auf Basis der bereinigten Daten
- Aussagekräftigeres Modell mit weiteren Merkmalen (z. B. Produktlinie, Land, Auftragsgröße)
- Statistische Tests für die saisonalen Unterschiede
