# 🏠 Yapay Zeka Destekli Ev Fiyat Tahmin Sistemi

Makine öğrenmesi regresyon modeli, interaktif veri görselleştirme ve Google Gemini API tabanlı yapay zeka asistanını bir araya getiren, **Docker** ile konteynerize edilip bulutta yayına alınmış web uygulamasıdır.

🔗 **Canlı Demo:** [Uygulamayı Aç]((https://ev-fiyat-tahmin.onrender.com))

---

## ✨ Öne Çıkan Özellikler

* **Makine Öğrenmesi ile Fiyat Tahmini:** Girilen metrekare (`m²`) değerine göre `Scikit-learn` regresyon modeli (`model.pkl`) ile anlık ev fiyatı tahmini.
* **Detaylı Finansal Analiz Kartları:**
  * Alt – üst fiyat bandı (±%10 piyasa aralığı)
  * Metrekare birim fiyatı (`TL/m²`)
  * Tahmini aylık kira getirisi
  * Ortalama amortisman (geri dönüş) süresi
* **İnteraktif Karşılaştırma Grafiği (`Chart.js`):** Kullanıcının girdiği metrekareyi piyasadaki standart daire büyüklükleriyle (`80, 100, 120, 150 m²`) yan yana karşılaştıran sütun grafiği.
* **AI Emlak Asistanı (Chatbot):** Google Gemini API entegrasyonlu (API bağlantısı olmadığında kesintisiz çalışan yerel yedek/fallback mekanizmalı) sohbet asistanı.
* **Konteynerizasyon & Bulut Dağıtımı:** Uygulama `Dockerfile` ile paketlenmiş ve **Render.com** üzerinde canlı olarak yayına alınmıştır.

---

## 🛠️ Kullanılan Teknolojiler

* **Backend:** Python, Flask, Scikit-learn
* **Frontend:** HTML5, CSS3, JavaScript, Chart.js
* **Yapay Zeka:** Google Gemini API (`google-genai`)
* **DevOps & Bulut:** Docker, Render.com, Git & GitHub

---

## 🏗️ Sistem Mimarisi

```text
Kullanıcı (Tarayıcı)
   │
   ▼
Render.com (Docker Container)
   │
   ├── Flask Web Sunucusu (app.py)
   │     ├── Makine Öğrenmesi Modeli (model.pkl) ──► Fiyat Tahmini
   │     └── AI Emlak Asistanı (/chat) ──► Google Gemini API (veya Yerel Fallback)
   │
   └── Arayüz (templates/index.html)
         └── Analiz Kartları + Chart.js Karşılaştırma Grafiği
dosyası
└── templates/
    └── index.html       # Web arayüzü ve chatbot widget tasarımı
