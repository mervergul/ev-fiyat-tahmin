import os
import re
import pickle
import numpy as np
from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)

# Eğitilmiş fiyat tahmin modelini yükle
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Google AI Studio (AQ. / AIza...) istemcisini başlat
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
client = None
if GEMINI_API_KEY:
    if GEMINI_API_KEY.startswith("AQ."):
        client = genai.Client(vertexai=True, api_key=GEMINI_API_KEY)
    else:
        client = genai.Client(api_key=GEMINI_API_KEY)


def akilli_emlak_asistani(mesaj: str) -> str:
    """API bağlantısı yoksa veya kota dolarsa yerel ML modeli ve emlak kurallarıyla yanıt üretir."""
    m = mesaj.lower()

    # Mesajın içinde metrekare geçiyorsa doğrudan eğitilmiş ML modelinden fiyat hesapla
    m2_eslesme = re.search(r"(\d+(?:[.,]\d+)?)\s*(?:m2|m²|metrekare|metre kare)", m)
    if m2_eslesme:
        deger = float(m2_eslesme.group(1).replace(",", "."))
        tahmin = model.predict(np.array([[deger]]))[0]
        return (
            f"Makine öğrenmesi modelimize göre {deger:g} m² büyüklüğündeki bir evin "
            f"tahmini piyasa değeri yaklaşık {tahmin:,.2f} TL'dir. "
            "Konum, bina yaşı ve cephe gibi faktörler fiyatı ±%15 etkileyebilir."
        )

    if any(k in m for k in ["merhaba", "selam", "iyi günler", "hey"]):
        return "Merhaba! Ben AI Emlak Danışmanı. Bana istediğiniz metrekareyi (örneğin '120 m2 ev ne kadar?') veya ev alım-satım sorularınızı sorabilirsiniz."

    if any(k in m for k in ["dikkat", "alırken", "tapu", "iskan", "deprem"]):
        return (
            "Ev alırken dikkat etmeniz gereken en önemli 4 nokta: "
            "1) Binanın iskan (yapı kullanma izin) belgesi ve kat mülkiyeti tapusu olması, "
            "2) Deprem yönetmeliğine uygunluğu ve zemin etüdü, "
            "3) Tapu üzerinde ipotek veya haciz kaydı bulunmaması, "
            "4) Ulaşım, okul ve çevre altyapı imkanlarıdır."
        )

    if any(k in m for k in ["kredi", "faiz", "peşinat", "ödeme"]):
        return (
            "Konut kredisi kullanırken bankalar genellikle ekspertiz değerinin belirli bir oranına kadar kredi kullandırır. "
            "Aylık taksitlerin hane gelirinizin %40'ını geçmemesine dikkat etmeniz bütçe sağlığınız için önemlidir."
        )

    if any(k in m for k in ["yatırım", "kira", "amortisman", "mantıklı"]):
        return (
            "Emlak yatırımında amortisman süresi (ev fiyatının aylık kiraya bölünmesi) Türkiye ortalamasında 14–18 yıl aralığındadır. "
            "Gelişmekte olan ulaşım akslarına yakın 1+1 ve 2+1 daireler genellikle daha hızlı kira getirisi sağlar."
        )

    if any(k in m for k in ["nasıl hesap", "model", "algoritma", "tahmin"]):
        return (
            "Fiyat tahmin sistemimiz Python ve Scikit-learn kütüphanesiyle eğitilmiş bir Regresyon modeli kullanmaktadır. "
            "Girdiğiniz metrekare değerini geçmiş emlak verilerinden öğrenilen katsayılarla işleyerek anlık piyasa tahmini üretir."
        )

    return (
        "Emlak danışmanı olarak metrekare bazlı anlık fiyat hesabı (örn. '145 m2 ev fiyatı nedir?'), "
        "tapu/iskan kontrolleri, konut kredisi ve kira amortismanı konularında yardımcı olabilirim. Hangi konuda bilgi istersiniz?"
    )


@app.route("/", methods=["GET", "POST"])
def index():
    tahmin = None
    metrekare = None
    if request.method == "POST":
        metrekare = float(request.form["metrekare"])
        sonuc = model.predict(np.array([[metrekare]]))[0]
        tahmin = f"{sonuc:,.2f} TL"
    return render_template("index.html", tahmin=tahmin, metrekare=metrekare)


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    kullanici_mesaji = data.get("message", "")

    if not kullanici_mesaji.strip():
        return jsonify({"reply": "Lütfen bir soru yazın."})

    # Önce Gemini API ile yanıt almayı dene
    if client:
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=kullanici_mesaji,
                config=types.GenerateContentConfig(
                    system_instruction=(
                        "Sen profesyonel, yardımsever bir Türk emlak danışmanısın. "
                        "Kullanıcılara ev fiyatları, metrekare hesabı, konut kredisi, "
                        "ev alım-satım süreçleri ve yatırım konularında kısa, net ve samimi Türkçe cevaplar ver."
                    )
                )
            )
            if response and response.text:
                return jsonify({"reply": response.text})
        except Exception:
            # API kota veya yetkilendirme hatası verirse kesintisiz yedek asistana geç
            pass

    return jsonify({"reply": akilli_emlak_asistani(kullanici_mesaji)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
