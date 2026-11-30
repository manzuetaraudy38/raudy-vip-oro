from flask import Flask
import requests
app = Flask(__name__)

def precio(symbol):
    url = f"https://data-api.binance.vision/api/v3/ticker/price?symbol={symbol}"
    r = requests.get(url, timeout=10)
    return float(r.json()['price'])

@app.route('/')
def home():
    try:
        oro = precio("PAXGUSDT")  # ORO
        euro = precio("EURUSDT")  # EURO vs DOLAR
        
        # Tu logica, jefe: cuando uno cae, el otro sube
        if oro < 3600 and euro > 1.08:
            señal_oro = "COMPRAR ORO"
            señal_euro = "ESPERAR EURO"
            color = "green"
            mensaje = "ORO BARATO - EURO ALTO - COMPRAR ORO"
        elif oro > 3650 and euro < 1.08:
            señal_oro = "VENDER ORO"
            señal_euro = "COMPRAR EURO"
            color = "red"
            mensaje = "ORO CARO - EURO BARATO - COMPRAR EURO"
        else:
            señal_oro = "ESPERAR"
            señal_euro = "ESPERAR"
            color = "orange"
            mensaje = "MERCADO EN ESPERA - NO ENTRAR TODAVIA"

        return f"""
        <body style="background:#0a0a1a;color:white;font-family:Arial;text-align:center;padding:20px">
        <h1>🤖 ROBOT RAUDY - ORO vs EURO</h1>
        <h2 style="color:{color}">{mensaje}</h2>
        <div style="display:flex;gap:15px;justify-content:center">
          <div style="background:#1a1a2e;padding:20px;border-radius:15px;width:40%">
            <h2>🥇 ORO - GOLD</h2>
            <h1>${oro:.2f}</h1>
            <h2 style="color:{color}">{señal_oro}</h2>
          </div>
          <div style="background:#1a1a2e;padding:20px;border-radius:15px;width:40%">
            <h2>💶 EURO vs DOLAR</h2>
            <h1>{euro:.5f}</h1>
            <h2 style="color:{color}">{señal_euro}</h2>
          </div>
        </div>
        <p>Cuando cae ORO, sube EURO - Cuando cae EURO, sube ORO</p>
        <p>Actualiza la pagina para ver precio nuevo</p>
        </body>
        """
    except Exception as e:
        return f"Error: {e}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
