import runpy

for datei in ["bereinigung.py", "analyst.py", "r2 _test.py"]:
    print(f"\n===== {datei} =====")
    runpy.run_path(datei)
 # Çizgi grafiği çizimi
df.plot(kind='line', x='X', y='Y')

# Histogram çizimi
df['Age'].plot(kind='hist')

# Nokta grafiği çizimi
df.plot(kind='scatter', x='X', y='Y')