import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Örnek ev metrekare ve fiyat verileri
veri = {
    'metrekare': [50, 65, 80, 95, 110, 125, 140, 160, 180, 200],
    'fiyat': [1200000, 1550000, 1900000, 2300000, 2650000, 3000000, 3400000, 3900000, 4400000, 4950000]
}

df = pd.DataFrame(veri)
X = df[['metrekare']]
y = df['fiyat']

model = LinearRegression()
model.fit(X, y)

with open('model.pkl', 'wb') as dosya:
    pickle.dump(model, dosya)

print("Başarılı! model.pkl dosyası oluşturuldu.")