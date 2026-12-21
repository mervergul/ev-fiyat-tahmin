import pickle
import re

import pandas as pd
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Modelin eğitim verisi 50-200 m² arasında; dışındaki tahmin güvenilmez
EN_AZ, EN_COK = 50, 200


def fiyat_hesapla(m2):
    return float(model.predict(pd.DataFrame({"metrekare": [m2]}))[0])


def tl(sayi):
    return f"{sayi:,.0f}".replace(",", ".") + " TL"


def aralik_uyarisi():
    return f"Lütfen {EN_AZ} ile {EN_COK} m² arasında bir değer girin."


# (anahtar kelime başlangıçları, cevap)
CEVAPLAR = [
    (("merhaba", "selam"), "Merhaba! '120 m2' gibi yazarsanız tahmini fiyatı söylerim."),
    (("tapu", "iskan", "deprem", "dikkat"),
     "Ev alırken iskan belgesini, tapudaki ipotek/haciz kaydını ve binanın deprem durumunu kontrol edin."),
    (("kredi", "faiz", "peşinat"),
     "Kredi tutarı ve faizi bankaya göre değişir; güncel teklifleri bankalardan alın."),
    (("nasıl", "model", "nereden", "veri"),
     "Fiyat, 10 örnek kayıtla eğitilen doğrusal regresyon modelinden gelir. Gerçek piyasa verisi değildir."),
]


def cevap_ver(mesaj):
    m = mesaj.replace("İ", "i").lower()
    eslesme = re.search(r"(\d+(?:[.,]\d+)?)\s*(?:m2|m²|metre ?kare)", m)
    if eslesme:
        m2 = float(eslesme.group(1).replace(",", "."))
        if not EN_AZ <= m2 <= EN_COK:
            return aralik_uyarisi()
        return f"{m2:g} m² için modelin tahmini: {tl(fiyat_hesapla(m2))}."
    kelimeler = re.findall(r"\w+", m)
    for anahtarlar, cevap in CEVAPLAR:
        if any(k.startswith(anahtarlar) for k in kelimeler):
            return cevap
    return "Bunu bilmiyorum. Fiyat için '120 m2' yazın ya da tapu, kredi veya modeli sorun."


@app.route("/", methods=["GET", "POST"])
def index():
    sonuc = hata = None
    metrekare = ""
    if request.method == "POST":
        metrekare = request.form.get("metrekare", "")
        try:
            m2 = float(metrekare.replace(",", "."))
        except ValueError:
            m2 = 0
        if EN_AZ <= m2 <= EN_COK:
            fiyat = fiyat_hesapla(m2)
            sonuc = {"fiyat": tl(fiyat), "birim": tl(fiyat / m2)}
        else:
            hata = aralik_uyarisi()
    return render_template("index.html", sonuc=sonuc, hata=hata, metrekare=metrekare)


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    mesaj = str(data.get("message", "")).strip()
    return jsonify({"reply": cevap_ver(mesaj) if mesaj else "Lütfen bir soru yazın."})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
