"""Niyet tanıyan küçük sohbet botu: TF-IDF + kosinüs benzerliği."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# niyet: (örnek sorular, cevap)
NIYETLER = {
    "selam": (["merhaba", "selam", "iyi günler"],
              "Merhaba! Fiyat için '120 m2' yazabilir ya da ev alımıyla ilgili soru sorabilirsiniz."),
    "dikkat": (["ev alırken nelere dikkat etmeliyim", "tapu kontrolü", "iskan belgesi", "deprem riski"],
               "İskan belgesini, tapudaki ipotek/haciz kaydını ve binanın deprem durumunu kontrol edin."),
    "kredi": (["konut kredisi", "kredi faizi ne kadar", "peşinat gerekir mi"],
              "Kredi tutarı ve faizi bankaya göre değişir; güncel teklifleri bankalardan alın."),
    "model": (["fiyatı nasıl hesaplıyorsun", "hangi model kullanılıyor", "veri nereden geliyor", "yapay zeka nasıl çalışıyor"],
              "Fiyatı, 10 örnek kayıtla eğitilen doğrusal regresyon hesaplar. Sorunuzu ise TF-IDF benzerliğiyle anlıyorum."),
    "etken": (["fiyatı neler etkiler", "konum fiyatı değiştirir mi", "ev alırken renk önemli mi", "bina yaşı önemli mi"],
              "Konum, bina yaşı, kat ve cephe fiyatı etkiler; renk kolayca değiştirilebilir. Modelim yalnızca m²'ye bakıyor."),
}

ornekler = [(o, ad) for ad, (liste, _) in NIYETLER.items() for o in liste]
vektorcu = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
matris = vektorcu.fit_transform([o for o, _ in ornekler])


def niyet_bul(mesaj):
    mesaj = mesaj.replace("İ", "i").lower()
    skorlar = cosine_similarity(vektorcu.transform([mesaj]), matris)[0]
    en_iyi = skorlar.argmax()
    if skorlar[en_iyi] < 0.45:
        return None, float(skorlar[en_iyi])
    return ornekler[en_iyi][1], float(skorlar[en_iyi])
