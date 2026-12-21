# Ev Fiyat Tahmini
https://ev-fiyat-tahmin.onrender.com

Metrekareye göre ev fiyatı tahmin eden, Docker ile paketlenmiş Flask uygulaması.
Model: scikit-learn doğrusal regresyon, `veri.csv` içindeki 10 örnek kayıtla eğitilir (gerçek piyasa verisi değildir).
Sohbet botu (`chatbot.py`) TF-IDF ve kosinüs benzerliğiyle sorunun niyetini tanır; dış API gerektirmez.
Sayfada eğitim verisi, regresyon doğrusu ve girilen ev grafik olarak gösterilir.

## Çalıştırma
    docker build -t ev-fiyat .
    docker run -p 5000:5000 ev-fiyat
Tarayıcıda http://localhost:5000
