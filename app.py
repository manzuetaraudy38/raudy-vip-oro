from flask import Flask, request
import requests
app = Flask(__name__)

def precio(s):
    try:
        url = f"https://data-api.binance.vision/api/v3/ticker/price?symbol={s}"
        return float(requests.get(url, timeout=10).json()['price'])
    except:
        return 0

@app.route('/')
def home():
    tf = request.args.get('tf', '240')
    oro = precio("PAXGUSDT")
    euro = precio("EURUSDT")
    # Precio comprar / vender simulado como tu foto
    oro_vender = oro - 0.32
    oro_comprar = oro + 0.32
    euro_vender = euro - 0.00057
    euro_comprar = euro + 0.00057
    def boton(t, label):
        a = "background:#FFD700;color:black" if t==tf else "background:#222;color:white"
        return f'<a href="/?tf={t}" style="{a};padding:8px 12px;border-radius:8px;text-decoration
