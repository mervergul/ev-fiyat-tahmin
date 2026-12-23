import pickle
import numpy as np
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# 2020-2021 veri.csv fiyatlarını 2026 güncel piyasa seviyesine taşımak için katsayı
FIYAT_CARPANI = 12.0

with open("model.pkl", "rb") as f:
    paket = pickle.load(f)
model, veri = paket["model"], paket["veri"]

# Veride bulunan il ve ilçeler
VERI_ILCELER = {il.lower(): sorted(g["ilce"].unique()) for il, g in veri.groupby("il")}

# 81 il ve ilçeleri (açılır listede her şehir için çıksın diye)
TUM_ILCELER = {
    "adana": ["seyhan", "cukurova", "yuregir", "saricam", "ceyhan", "kozan"],
    "adiyaman": ["merkez", "kahta", "besni", "golbasi"],
    "afyonkarahisar": ["merkez", "sandikli", "bolvadin", "dinar", "emirdag"],
    "agri": ["merkez", "dogubayazit", "patnos", "diyadin"],
    "aksaray": ["merkez", "ortakoy", "eskil", "guzelyurt"],
    "amasya": ["merkez", "merzifon", "suluova", "tasova"],
    "ankara": ["cankaya", "kecioren", "yenimahalle", "mamak", "etimesgut", "sincan", "golbasi", "pursaklar", "altindag"],
    "antalya": ["muratpasa", "konyaalti", "kepez", "alanya", "manavgat", "kas", "kemer", "serik"],
    "ardahan": ["merkez", "gole", "cildir"],
    "artvin": ["merkez", "hopa", "arhavi", "borcka"],
    "aydin": ["efeler", "kusadasi", "didim", "nazilli", "soke", "incirliova"],
    "balikesir": ["karesi", "altieylul", "bandirma", "edremit", "ayvalik", "gonen"],
    "bartin": ["merkez", "amasra", "ulus"],
    "batman": ["merkez", "kozluk", "sason"],
    "bayburt": ["merkez", "demirozu"],
    "bilecik": ["merkez", "bozuyuk", "osmaneli"],
    "bingol": ["merkez", "genc", "solhan"],
    "bitlis": ["merkez", "tatvan", "ahlat", "guroymak"],
    "bolu": ["merkez", "gerede", "mengen", "goynuk"],
    "burdur": ["merkez", "bucak", "golhisar"],
    "bursa": ["nilufer", "osmangazi", "yildirim", "mudanya", "inegol", "gemlik", "gorukle"],
    "canakkale": ["merkez", "biga", "gelibolu", "ayvacik", "can", "ezine"],
    "cankiri": ["merkez", "cerkes", "ilgaz"],
    "corum": ["merkez", "sungurlu", "osmancik", "alaca"],
    "denizli": ["pamukkale", "merkezefendi", "civril", "acipayam"],
    "diyarbakir": ["kayapinar", "baglar", "yenisehir", "sur", "ergani"],
    "duzce": ["merkez", "akcakoca", "kaynasli"],
    "edirne": ["merkez", "kesan", "uzunkopru", "ipsala"],
    "elazig": ["merkez", "kovancilar", "karakocan"],
    "erzincan": ["merkez", "tercan", "uzumlu"],
    "erzurum": ["yakutiye", "palandoken", "aziziye", "oltu"],
    "eskisehir": ["odunpazari", "tepebasi", "sivrihisar"],
    "gaziantep": ["sahinbey", "sehitkamil", "nizip", "islahiye"],
    "giresun": ["merkez", "bulancak", "tirebolu", "espiye"],
    "gumushane": ["merkez", "kelkit", "siran"],
    "hakkari": ["merkez", "yuksekova", "semdinli"],
    "hatay": ["antakya", "iskenderun", "kirikhan", "defne", "dortyol", "arsuz", "samandag", "reyhanli"],
    "igdir": ["merkez", "tuzluca", "aralik"],
    "isparta": ["merkez", "egirdir", "yalvac", "senirkent"],
    "istanbul": ["kadikoy", "besiktas", "sisli", "uskudar", "beylikduzu", "bakirkoy", "maltepe", "pendik", "beyoglu", "fatih", "atasehir", "sariyer", "umraniye", "bagcilar", "avcilar", "kartal", "zeytinburnu", "bayrampasa"],
    "izmir": ["konak", "karsiyaka", "bornova", "buca", "cesme", "urla", "balcova", "bayrakli", "cigli", "gaziemir", "narlidere"],
    "kahramanmaras": ["onikisubat", "dulkadiroglu", "elbistan", "afsin"],
    "karabuk": ["merkez", "safranbolu", "yenice"],
    "karaman": ["merkez", "ermenek"],
    "kars": ["merkez", "sarikamis", "kagizman"],
    "kastamonu": ["merkez", "tosya", "taskopru", "inebolu"],
    "kayseri": ["melikgazi", "kocasinan", "talas", "develi"],
    "kirikkale": ["merkez", "yahsihan", "keskin"],
    "kirklareli": ["merkez", "luleburgaz", "babaeski"],
    "kirsehir": ["merkez", "kaman", "mucur"],
    "kilis": ["merkez", "musabeyli"],
    "kocaeli": ["izmit", "gebze", "darica", "korfez", "golcuk", "derince", "cayirova"],
    "konya": ["selcuklu", "meram", "karatay", "eregli", "aksehir", "beysehir"],
    "kutahya": ["merkez", "tavsanli", "simav", "gediz"],
    "malatya": ["battalgazi", "yesilyurt", "dogansehir"],
    "manisa": ["yunusemre", "sehzadeler", "akhisar", "turgutlu", "salihli", "soma"],
    "mardin": ["artuklu", "kiziltepe", "midyat", "nusaybin"],
    "mersin": ["yenisehir", "mezitli", "toroslar", "akdeniz", "tarsus", "erdemli", "silifke"],
    "mugla": ["bodrum", "fethiye", "marmaris", "mentese", "datca", "milas", "ortaca", "dalaman"],
    "mus": ["merkez", "bulanik", "malazgirt"],
    "nevsehir": ["merkez", "urgup", "avanos", "gulsehir"],
    "nigde": ["merkez", "bor", "ulukisla"],
    "ordu": ["altinordu", "unye", "fatsa", "persembe"],
    "osmaniye": ["merkez", "kadirli", "duzici"],
    "rize": ["merkez", "cayeli", "ardesen", "pazar"],
    "sakarya": ["adapazari", "serdivan", "erenler", "sapanca", "hendek", "akyazi"],
    "samsun": ["atakum", "ilkadim", "canik", "bafra", "carsamba"],
    "sanliurfa": ["haliliye", "karakopru", "eyyubiye", "siverek", "viransehir"],
    "siirt": ["merkez", "kurtalan", "pervari"],
    "sinop": ["merkez", "boyabat", "gerze"],
    "sivas": ["merkez", "sarkisla", "susehri"],
    "sirnak": ["merkez", "cizre", "silopi", "idil"],
    "tekirdag": ["suleymanpasa", "corlu", "cerkezkoy", "kapakli", "ergene"],
    "tokat": ["merkez", "erbaa", "turhal", "niksar"],
    "trabzon": ["ortahisar", "akcaabat", "yomra", "arsin", "of"],
    "tunceli": ["merkez", "pertek", "ozvacik"],
    "usak": ["merkez", "banaz", "esme"],
    "van": ["ipekyolu", "tusba", "edremit", "ercis"],
    "yalova": ["merkez", "cinarcik", "ciftlikkoy", "armutlu"],
    "yozgat": ["merkez", "sorgun", "akdagmadeni"],
    "zonguldak": ["merkez", "eregli", "caycuma", "devrek"],
}

TUM_ILLER = sorted(TUM_ILCELER.keys())

# Veride olmayan iller için örnek 2026 taban m² fiyatı (TL)
IL_M2_TABAN = {
    "istanbul": 48000, "mugla": 42000, "antalya": 38000, "izmir": 36000, "ankara": 29000,
    "bursa": 26000, "aydin": 30000, "canakkale": 28000, "yalova": 27000, "kocaeli": 26000,
    "tekirdag": 24000, "mersin": 24000, "adana": 22000, "eskisehir": 24000, "trabzon": 23000,
}
VARSAYILAN_M2_TABAN = 20000

DENIZ_CARPANLARI = {
    "yok": 1.00,
    "uzak": 1.03,
    "yakin": 1.15,
    "sahil": 1.28,
}

ODA_CARPANLARI = {
    "1+1": 0.92,
    "2+1": 1.00,
    "3+1": 1.08,
    "4+1": 1.16,
    "5+1+": 1.25,
}


def kat_carpani_hesapla(bulundugu_kat, toplam_kat):
    if bulundugu_kat <= 0:
        return 0.88
    elif bulundugu_kat == 1:
        return 0.95
    elif bulundugu_kat == toplam_kat:
        return 0.94
    elif bulundugu_kat >= toplam_kat * 0.4 and bulundugu_kat <= toplam_kat * 0.8:
        return 1.06
    return 1.02


def kira_carpani_hesapla(il, oda, deniz, yas):
    ay = 195
    il_k = il.lower().strip()
    if il_k in ["istanbul", "mugla", "antalya", "izmir"]:
        ay += 40
    elif il_k in ["ankara", "bursa", "kocaeli", "mersin", "adana"]:
        ay += 10
    else:
        ay -= 15

    if deniz == "sahil":
        ay += 35
    elif deniz == "yakin":
        ay += 15

    if oda == "1+1":
        ay -= 25
    elif oda == "2+1":
        ay -= 10
    elif oda in ["4+1", "5+1+"]:
        ay += 15

    if yas <= 3:
        ay += 15
    elif yas >= 20:
        ay -= 15

    return max(140, min(320, ay))


def tahmin_et(il, ilce, m2_listesi, yas, ek_carpan):
    il_kucuk = il.lower().strip()
    ilce_kucuk = ilce.lower().strip()

    if il_kucuk in VERI_ILCELER and ilce_kucuk in VERI_ILCELER[il_kucuk]:
        X = pd.DataFrame({"il": il_kucuk, "ilce": ilce_kucuk, "m2_brut": m2_listesi, "bina_yasi": yas})
        baz = np.exp(model.predict(X)) * FIYAT_CARPANI
        kaynak = "ml"
    else:
        taban_m2 = IL_M2_TABAN.get(il_kucuk, VARSAYILAN_M2_TABAN)
        yas_etkisi = max(0.65, 1.0 - (yas * 0.011))
        baz = np.array([m * taban_m2 * yas_etkisi for m in m2_listesi])
        kaynak = "tahmin"

    return baz * ek_carpan, kaynak


def tl(sayi):
    return f"{sayi:,.0f}".replace(",", ".") + " TL"


def eksen_etiketi(tutar):
    if tutar >= 1_000_000:
        return f"{tutar / 1_000_000:,.1f}M".replace(",", ".")
    return f"{tutar / 1_000:,.0f} bin".replace(",", ".")


def grafik_ciz(il, ilce, m2, yas, ek_carpan):
    alanlar = list(range(50, 271, 10))
    fiyatlar, _ = tahmin_et(il, ilce, alanlar + [m2], yas, ek_carpan)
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
    secim = {
        "il": "istanbul", "ilce": "", "m2": "120", "yas": "5",
        "toplam_kat": "10", "bulundugu_kat": "4", "oda": "3+1", "deniz": "yok"
    }
    sonuc = grafik = mesaj = None

    if request.method == "POST":
        secim = {k: request.form.get(k, secim[k]) for k in secim}
        try:
            m2 = float(secim["m2"])
            yas = int(secim["yas"])
            toplam_kat = int(secim["toplam_kat"])
            bulundugu_kat = int(secim["bulundugu_kat"])
            gecerli = (
                secim["il"].lower() in TUM_ILLER
                and 50 <= m2 <= 270
                and 0 <= yas <= 50
                and 1 <= toplam_kat <= 60
                and 0 <= bulundugu_kat <= toplam_kat
            )
        except (ValueError, KeyError):
            gecerli = False

        if gecerli:
            kat_c = kat_carpani_hesapla(bulundugu_kat, toplam_kat)
            deniz_c = DENIZ_CARPANLARI.get(secim["deniz"], 1.0)
            oda_c = ODA_CARPANLARI.get(secim["oda"], 1.0)
            ek_carpan = kat_c * deniz_c * oda_c

            fiyatlar, kaynak = tahmin_et(secim["il"], secim["ilce"], [m2], yas, ek_carpan)
            fiyat = fiyatlar[0]
            h = paket["hata"]
            sayi = int((veri["ilce"].str.lower().eq(secim["ilce"].lower()) & veri["il"].str.lower().eq(secim["il"].lower())).sum())
            kira_ayi = kira_carpani_hesapla(secim["il"], secim["oda"], secim["deniz"], yas)

            sonuc = {
                "fiyat": tl(fiyat),
                "alt": tl(fiyat * (1 - h)),
                "ust": tl(fiyat * (1 + h)),
                "m2_fiyat": tl(fiyat / m2),
                "kira": tl(fiyat / kira_ayi),
                "amortisman": round(kira_ayi / 12, 1),
                "sayi": sayi,
                "kaynak": kaynak,
            }
            grafik = grafik_ciz(secim["il"], secim["ilce"], m2, yas, ek_carpan)
        else:
            mesaj = "Lütfen geçerli değerler girin (m²: 50–270, yaş: 0–50, daire katı ≤ bina kat sayısı)."

    return render_template(
        "index.html",
        tum_iller=TUM_ILLER,
        ilceler=TUM_ILCELER,
        secim=secim,
        sonuc=sonuc,
        grafik=grafik,
        mesaj=mesaj,
        hata=round(paket["hata"] * 100),
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
