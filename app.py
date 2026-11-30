from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

with open('model.pkl', 'rb') as dosya:
    model = pickle.load(dosya)

@app.route('/', methods=['GET', 'POST'])
def ana_sayfa():
    tahmini_fiyat = None
    girilen_m2 = None

    if request.method == 'POST':
        girilen_m2 = float(request.form['metrekare'])
        tahmin = model.predict(np.array([[girilen_m2]]))
        tahmini_fiyat = f"{tahmin[0]:,.2f} TL"

    return render_template('index.html', fiyat=tahmini_fiyat, m2=girilen_m2)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)