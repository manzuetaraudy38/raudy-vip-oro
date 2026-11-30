from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route('/')
def home():
    try:
        # Link BUENO que SÍ funciona en Suiza y USA, jefe
        url = "https://data-api.binance.vision/api/v3/ticker/price?symbol=BTCUSDT"
        r = requests.get(url, timeout=10)
        data = r.json()
        precio = float(data['price'])
        
        señal = "VENDER" if precio > 90000 else "COMPRAR"
        
        return jsonify({
            "robot": "Robot Raudy",
            "precio": precio,
            "señal": señal,
            "estado": "FUNCIONANDO - YA ARREGLADO"
        })
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
