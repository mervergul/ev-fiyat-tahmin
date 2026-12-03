import os
import pickle
import numpy as np
from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types

app = Flask(__name__)

# Eğitilmiş fiyat tahmin modelini yükle
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Gemini API istemcisini başlat
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "BURAYA_API_ANAHTARINI_YAZ")
client = genai.Client(api_key=GEMINI_API_KEY)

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
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"reply": f"Bağlantı hatası oluştu: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
