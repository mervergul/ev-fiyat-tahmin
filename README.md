# 🏠 Ev Fiyat Tahmin Sistemi

Şehir, ilçe, brüt metrekare ve bina yaşına göre ev fiyatı tahmin eden, **Docker** ile paketlenmiş ve **Render** üzerinde canlı yayına alınmış Flask web uygulaması.

🔗 **Canlı Demo:** [Uygulamayı Aç](https://ev-fiyat-tahmin.onrender.com)

---

## ✨ Özellikler

* **Çok Değişkenli Fiyat Tahmini:** İl, ilçe, brüt m² (`50–270`) ve bina yaşı (`0–31`) değerlerine göre tahmini satış fiyatı üretir.
* **Güncel Piyasa Ölçeklendirmesi:** 2020–2021 dönemine ait tarihsel veri seti üzerinden eğitilen modelin çıktıları, `app.py` içindeki `FIYAT_CARPANI` katsayısıyla günümüz piyasa koşullarına ölçeklendirilir.
* **Alt–Üst Fiyat Aralığı ve Grafik:** Modelin test verisindeki ortanca hata payına göre güven bandı sunar ve aynı ilçe/bina yaşı için m² değiştikçe fiyatın nasıl yükseldiğini SVG grafikle gösterir.
* **Docker & Bulut Desteği:** Uygulama `Dockerfile` üzerinden otomatik olarak model eğitimi yapıp (`model_egit.py`) Gunicorn ile ayağa kalkacak şekilde yapılandırılmıştır.

---

## 📊 Veri Seti ve Model

* **Veri (`veri.csv`):** 2020–2021 dönemine ait temizlenmiş satılık daire ilanları. Tarihsel veri seti olduğu için fiyatlar `FIYAT_CARPANI` ile 2026 piyasa koşullarına ölçeklendirilmiştir.  
  Kaynak: [busekoseoglu/WebScraping_HousePricePrediction](https://github.com/busekoseoglu/WebScraping_HousePricePrediction)
* **Model (`model_egit.py`):** `scikit-learn` tabanlı `RandomForestRegressor` (100 ağaç).  
  * Kategorik sütunlar (`il`, `ilce`) `OneHotEncoder` ile dönüştürülür.
  * Aşırı pahalı evlerin sapmasını azaltmak için hedef değişken (`fiyat`) logaritmik ölçekte eğitilir.
  * Verinin %20'si test için ayrılır ve ortanca yüzde hata hesaplanarak modele (`model.pkl`) kaydedilir.

---

## 🛠️ Kullanılan Teknolojiler

* **Backend:** Python, Flask, Gunicorn
* **Veri & Makine Öğrenmesi:** Pandas, NumPy, Scikit-learn
* **DevOps:** Docker, Render.com

---

## 🚀 Docker ile Yerelde Çalıştırma

1. **İmajı oluşturun:**
   ```bash
   docker build -t ev-fiyat .
