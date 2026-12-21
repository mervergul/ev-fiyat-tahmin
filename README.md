# Ev Fiyat Tahmini
https://ev-fiyat-tahmin.onrender.com

Şehir, ilçe, brüt m² ve bina yaşına göre ev fiyatı tahmin eden, Docker ile paketlenmiş Flask uygulaması.

- Veri: `veri.csv`, 2020-2021 satılık daire ilanları (temizlenmiş). Kaynak: https://github.com/busekoseoglu/WebScraping_HousePricePrediction
- Model: scikit-learn rastgele orman; verinin %20'si ile test edilir (`model_egit.py`).

## Çalıştırma
    docker build -t ev-fiyat .
    docker run -p 5000:5000 ev-fiyat
Tarayıcıda http://localhost:5000
