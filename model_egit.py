import pickle

import numpy as np
import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder

# 1) Veriyi oku ve temizle
df = pd.read_csv("veri.csv")
df["il"] = df["il"].str.strip()
df["ilce"] = df["ilce"].str.strip()
df = df[df["m2_brut"].between(40, 300) & df["fiyat"].between(50_000, 5_000_000)]

X = df[["il", "ilce", "m2_brut", "bina_yasi"]]
y = np.log(df["fiyat"])  # logaritma: çok pahalı evler modeli daha az saptırır

# 2) Verinin %20'sini test için ayır
X_egitim, X_test, y_egitim, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3) Şehir/ilçeyi 0-1 sütunlarına çevir, rastgele orman eğit
model = make_pipeline(
    make_column_transformer((OneHotEncoder(handle_unknown="ignore"), ["il", "ilce"]), remainder="passthrough"),
    RandomForestRegressor(n_estimators=100, min_samples_leaf=3, random_state=42),
)
model.fit(X_egitim, y_egitim)

# 4) Hiç görmediği evlerde hatayı ölç
gercek, tahmin = np.exp(y_test), np.exp(model.predict(X_test))
hata = float(np.median(np.abs(tahmin - gercek) / gercek))
print(f"Ortanca hata: %{hata * 100:.1f}")

with open("model.pkl", "wb") as dosya:
    pickle.dump({"model": model, "hata": hata, "veri": df}, dosya)
