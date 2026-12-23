# 🏠 Ev Fiyat Tahmin Sistemi

81 il destekli, makine öğrenmesi tabanlı gayrimenkul değerleme ve yatırım analizi web uygulaması.

**Canlı Demo:**[Uygulamayı Aç] (https://ev-fiyat-tahmin.onrender.com)

## Özellikler
- **81 İl ve İlçe Desteği:** Türkiye'deki tüm iller ve popüler ilçeleri için dinamik fiyat tahmini.
- **Hibrit Tahmin Altyapısı:** Eğitim veri setinde (`veri.csv`) yer alan il/ilçelerde `RandomForestRegressor` modeli (`model.pkl`), diğer bölgelerde ise bölgesel taban m² fiyatı ve özellik çarpanları kullanılır.
- **Gelişmiş Parametreler:** Brüt m², oda sayısı, bina yaşı, bina toplam kat sayısı, dairenin bulunduğu kat ve denize yakınlık bilgilerini hesaba katar.
- **Dinamik Kira ve Amortisman Hesabı:** Şehre, oda sayısına, denize yakınlığa ve bina yaşına göre değişen tahmini aylık kira ve geri dönüş (amortisman) süresi.
- **Görselleştirme:** Seçilen özelliklere göre m²'ye bağlı fiyat değişimini gösteren interaktif SVG grafiği.
- **Modern Arayüz:** Koyu tema (Dark Mode) ve pembe vurgulu responsive tasarım.

## Kullanılan Teknolojiler
- **Backend:** Python, Flask
- **Makine Öğrenmesi & Veri:** scikit-learn (`RandomForestRegressor`), pandas, numpy
- **Frontend:** HTML5, CSS3, JavaScript, SVG
- **Yayınlama (Deploy):** Docker, Render

## Proje Yapısı
- `app.py`: Flask uygulaması, tahmin mantığı, 81 il/ilçe sözlüğü ve dinamik amortisman hesaplamaları.
- `templates/index.html`: Koyu temalı kullanıcı arayüzü ve grafik gösterimi.
- `model.pkl`: Önceden eğitilmiş makine öğrenmesi modeli.
- `veri.csv`: 2020–2021 dönemine ait örnek emlak ilan verisi (2026 piyasa katsayısıyla ölçeklendirilmiştir).
