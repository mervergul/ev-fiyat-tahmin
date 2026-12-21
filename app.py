import pickle
import re

import pandas as pd
from flask import Flask, jsonify, render_template, request

from chatbot import NIYETLER, niyet_bul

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


def cevap_ver(mesaj):
    m = mesaj.replace("İ", "i").lower()
    eslesme = re.search(r"(\d+(?:[.,]\d+)?)\s*(?:m2|m²|metre ?kare)", m)
    if eslesme:
        m2 = float(eslesme.group(1).replace(",", "."))
        if not EN_AZ <= m2 <= EN_COK:
            return aralik_uyarisi()
        return f"{m2:g} m² için modelin tahmini: {tl(fiyat_hesapla(m2))}."
    niyet, skor = niyet_bul(mesaj)
    if niyet:
        return f"{NIYETLER[niyet][1]} (benzerlik: %{skor * 100:.0f})"
    return "Bunu henüz bilmiyorum. Fiyat, tapu, kredi veya model hakkında sorabilirsiniz."


veri = pd.read_csv("veri.csv")


def konum(m2, fiyat):
    """Değeri grafikteki (SVG) koordinata çevirir."""
    return round(50 + (m2 - 50) * 340 / 150, 1), round(200 - fiyat * 180 / 5_500_000, 1)


@app.route("/", methods=["GET", "POST"])
def index():
    sonuc = hata = nokta = None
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
            nokta = konum(m2, fiyat)
        else:
            hata = aralik_uyarisi()
    return render_template("index.html", sonuc=sonuc, hata=hata, metrekare=metrekare,
                           nokta=nokta, noktalar=[konum(x, y) for x, y in veri.values],
                           cizgi=[konum(x, fiyat_hesapla(x)) for x in (EN_AZ, EN_COK)])


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    mesaj = str(data.get("message", "")).strip()
    return jsonify({"reply": cevap_ver(mesaj) if mesaj else "Lütfen bir soru yazın."})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
