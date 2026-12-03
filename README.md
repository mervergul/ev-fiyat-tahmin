# 🏠 AI Destekli Ev Fiyat Tahmin Sistemi ve Emlak Asistanı
https://ev-fiyat-tahmin.onrender.com
Bu proje; makine öğrenmesi (Machine Learning) kullanarak girilen metrekare değerine göre tahmini konut fiyatı hesaplayan ve entegre yapay zekâ destekli sohbet botu (AI Emlak Danışmanı) ile emlak süreçlerine dair soruları yanıtlayan Dockerize edilmiş bir web uygulamasıdır.

## 🚀 Özellikler

* **Metrekare Bazlı Fiyat Tahmini:** `Scikit-learn` kütüphanesi ile eğitilmiş regresyon modeli (`model.pkl`) aracılığıyla anlık konut değeri hesaplar.
* **AI Emlak Danışmanı (Chatbot):** Sağ alt köşedeki etkileşimli sohbet arayüzü üzerinden Google Gemini API (`google-genai`) ve yerel makine öğrenmesi modeli entegrasyonu ile emlak, tapu/iskan, kredi ve metrekare bazlı sorulara gerçek zamanlı yanıt verir.
* **Docker Desteği:** Tüm bağımlılıkları izole bir konteyner içerisinde paketleyerek farklı ortamlarda tek komutla çalıştırılabilir.

## 🛠️ Kullanılan Teknolojiler

* **Backend:** Python 3.11, Flask
* **Makine Öğrenmesi & Veri İşleme:** Scikit-learn, NumPy, Pandas
* **Yapay Zekâ Entegrasyonu:** Google GenAI SDK (`gemini-2.5-flash`)
* **Frontend:** HTML5, CSS3, Vanilla JavaScript
* **Konteynerizasyon:** Docker

## 📂 Proje Yapısı

```text
ev-fiyat-tahmin/
├── app.py               # Flask sunucusu, tahmin uç noktası ve chatbot mantığı
├── model_egit.py        # Makine öğrenmesi modelini eğiten ve kaydeden betik
├── model.pkl            # Eğitilmiş fiyat tahmin modeli
├── requirements.txt     # Python bağımlılık listesi
├── Dockerfile           # Docker imaj yapılandırma dosyası
└── templates/
    └── index.html       # Web arayüzü ve chatbot widget tasarımı
