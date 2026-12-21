import pickle

import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("veri.csv")
model = LinearRegression().fit(df[["metrekare"]], df["fiyat"])

with open("model.pkl", "wb") as dosya:
    pickle.dump(model, dosya)

print("R2 skoru:", round(model.score(df[["metrekare"]], df["fiyat"]), 4))
