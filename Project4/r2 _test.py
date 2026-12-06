import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/sales_data_sample.csv", encoding="cp1252")
df = df[df["YEAR_ID"].between(2003, 2004)]

# Merkmale (X) und Zielgröße (y)
X = df[["QUANTITYORDERED", "PRICEEACH"]]
y = df["SALES"]

# 80 % Training, 20 % Test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Modell trainieren
modell = LinearRegression().fit(X_train, y_train)

# Ergebnisse
print(f"R² Training: {modell.score(X_train, y_train):.4f}")
print(f"R² Test:     {modell.score(X_test, y_test):.4f}")
print("Koeffizienten:", dict(zip(X.columns, modell.coef_.round(2))))
print("Achsenabschnitt:", round(modell.intercept_, 2))
