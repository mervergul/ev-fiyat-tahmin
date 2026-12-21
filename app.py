import pickle

import numpy as np
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# 2020-2021 veri.csv fiyatlarını 2026 güncel piyasa seviyesine taşımak için katsayı.
# Kendi ilçenizdeki gerçek ilan fiyatlarına göre bu sayıyı (örn. 7.0 - 12.0) güncelleyebilirsiniz.
FIYAT_CARPANI = 12.0

with open("model.pkl", "rb") as f:
    paket = pickle.load(f)
model, veri = paket["model"], paket["veri"]

# Seçim kutuları: her şehrin veride bulunan ilçeleri
ILCELER = {il: sorted(g["ilce"].unique()) for il, g in veri.groupby("il")}


def tahmin_et(il, ilce, m2_listesi, yas):
    X = pd.DataFrame({"il": il, "ilce": ilce, "m2_brut": m2_listesi, "bina_yasi": yas})
    return np.exp(model.predict(X)) * FIYAT_CARPANI


def tl(sayi):
    return f"{sayi:,.0f}".replace(",", ".") + " TL"


def eksen_etiketi(tutar):
    if tutar >= 1_000_000:
        return f"{tutar / 1_000_000:,.1f}M".replace(",", ".")
    return f"{tutar / 1_000:,.0f} bin".replace(",", ".")


def grafik_ciz(il, ilce, m2, yas):
    """Aynı ilçe ve yaş için m² değiştikçe tahmin (SVG koordinatları)."""
    alanlar = list(range(50, 271, 10))
    fiyatlar = tahmin_et(il, ilce, alanlar + [m2], yas)
    tavan = fiyatlar.max() * 1.1

    def x(a):
        return round(60 + (a - 50) * 320 / 220, 1)

    def y(f):
        return round(200 - f * 180 / tavan, 1)

    return {
        "cizgi": " ".join(f"{x(a)},{y(f)}" for a, f in zip(alanlar, fiyatlar[:-1])),
        "nokta": (x(m2), y(fiyatlar[-1])),
        "eksen": [(eksen_etiketi(tavan * o), y(tavan * o)) for o in (0, 0.5, 1)],
    }


@app.route("/", methods=["GET", "POST"])
def index():
    secim = {"il": "", "ilce": "", "m2": "", "yas": ""}
    sonuc = grafik = mesaj = None
    if request.method == "POST":
        secim = {k: request.form.get(k, "") for k in secim}
        try:
            m2, yas = float(secim["m2"]), int(secim["yas"])
            gecerli = secim["ilce"] in ILCELER[secim["il"]] and 50 <= m2 <= 270 and 0 <= yas <= 31
        except (ValueError, KeyError):
            gecerli = False
        if gecerli:
            fiyat = tahmin_et(secim["il"], secim["ilce"], [m2], yas)[0]
            h = paket["hata"]
            sayi = int((veri["ilce"].eq(secim["ilce"]) & veri["il"].eq(secim["il"])).sum())
            sonuc = {"fiyat": tl(fiyat), "alt": tl(fiyat * (1 - h)), "ust": tl(fiyat * (1 + h)), "sayi": sayi}
            grafik = grafik_ciz(secim["il"], secim["ilce"], m2, yas)
        else:
            mesaj = "Şehir ve ilçe seçin; m² 50-270, bina yaşı 0-31 olmalı."
    return render_template("index.html", ilceler=ILCELER, secim=secim, sonuc=sonuc,
                           grafik=grafik, mesaj=mesaj, hata=round(paket["hata"] * 100))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
