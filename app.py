from flask import Flask, jsonify
import requests

app = Flask(__name__)

# Este link SÍ funciona en Suiza, jefe
URL = "https://data-api.binance.vision/api/v3/ticker/price?symbol=BTCUSDT"

@app.route('/')
def home():
    try:
        r = requests.get(URL, timeout=10)
        data = r.json()
        precio = float(data['price'])
        
        # Robot señal simple, jefe
        if precio > 90000:
            señal = "VENDER"
        else:
            señal = "COMPRAR"
            
        return jsonify({
            "robot": "Robot Raudy",
            "moneda": "BTCUSDT",
            "precio": precio,
            "señal": señal,
            "estado": "FUNCIONANDO"
        })
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
