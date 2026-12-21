# Ev Fiyat Tahmini
https://ev-fiyat-tahmin.onrender.com

Metrekareye göre ev fiyatı tahmin eden, Docker ile paketlenmiş Flask uygulaması.
Model: scikit-learn doğrusal regresyon, `model_egit.py` içindeki 10 örnek kayıtla eğitilir (gerçek piyasa verisi değildir).
Soru kutusu kural tabanlıdır; dış API veya anahtar gerektirmez.

## Çalıştırma
    docker build -t ev-fiyat .
    docker run -p 5000:5000 ev-fiyat
Tarayıcıda http://localhost:5000
