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
    tf = request.args.get('tf', '60')  # 1,5,15,60,240
    oro = precio("PAXGUSDT")
    euro = precio("EURUSDT")
    if oro < 3600 and euro > 1.08:
        msg = "ORO BARATO - COMPRAR ORO"
        color = "green"
    elif oro > 3650 and euro < 1.08:
        msg = "EURO BARATO - COMPRAR EURO"
        color = "red"
    else:
        msg = "MERCADO EN ESPERA - NO ENTRAR TODAVIA"
        color = "orange"
    def boton(t, label):
        activo = "background:#FFD700;color:black" if t==tf else "background:#333;color:white"
        return f'<a href="/?tf={t}" style="{activo};padding:10px 14px;border-radius:10px;text-decoration:none;font-weight:bold">{label}</a>'
    btns = "".join([boton("1","1m"), boton("5","5m"), boton("15","15m"), boton("60","1h"), boton("240","4h")])
    return f"""
    <body style="background:#0a0a1a;color:white;font-family:Arial;text-align:center;padding:10px;margin:0">
    <h2>🤖 ROBOT RAUDY - ORO vs EURO</h2>
    <h3 style="color:{color}">{msg}</h3>
    <p>🥇 ORO: ${oro:.2f} | 💶 EURO: {euro:.5f}</p>
    <div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap">{btns}</div>
    <p>Temporalidad: {tf} minutos</p>
    <h3>🥇 ORO - GOLD</h3>
    <div class="tradingview-widget-container"><div id="tv_oro"></div>
    <script src="https://s3.tradingview.com/tv.js"></script>
    <script>new TradingView.widget({{"autosize":true,"symbol":"OANDA:XAUUSD","interval":"{tf}","timezone":"Europe/Zurich","theme":"dark","style":"1","locale":"es","container_id":"tv_oro","height":350}});</script></div>
    <h3>💶 EURO vs DOLAR</h3>
    <div class="tradingview-widget-container"><div id="tv_euro"></div>
    <script>new TradingView.widget({{"autosize":true,"symbol":"OANDA:EURUSD","interval":"{tf}","timezone":"Europe/Zurich","theme":"dark","style":"1","locale":"es","container_id":"tv_euro","height":350}});</script></div>
    <p>Cuando cae ORO, sube EURO - Cuando cae EURO, sube ORO</p>
    </body>
    """
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
    """
