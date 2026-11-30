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
    oro_vender = oro - 0.32
    oro_comprar = oro + 0.32
    euro_vender = euro - 0.00057
    euro_comprar = euro + 0.00057
    def boton(t, label):
        a = "background:#FFD700;color:black" if t==tf else "background:#222;color:white"
        return f'<a href="/?tf={t}" style="{a};padding:8px 12px;border-radius:8px;text-decoration:none;font-weight:bold;margin:2px">{label}</a>'
    btns = "".join([boton("1","1m"), boton("5","5m"), boton("15","15m"), boton("60","1h"), boton("240","4h")])
    tf_label = {"1":"1m","5":"5m","15":"15m","60":"1h","240":"4h"}[tf]
    html = f"""
    <body style="background:#0b0e1a;color:white;font-family:Arial;margin:0;padding:10px;text-align:center">
    <h2>ROBOT RAUDY - GOLD</h2>
    <div>{btns}</div>
    <p>Temporalidad: {tf_label}</p>
    <div style="background:#131729;border-radius:12px;padding:10px;margin-bottom:12px">
      <div style="text-align:left"><b>Euro vs US Dollar - {tf_label}</b><br>{euro:.5f}</div>
      <div style="display:flex;justify-content:center;gap:10px;margin:10px">
        <div style="background:#ff2d55;padding:12px 18px;border-radius:10px"><b>{euro_vender:.5f}</b><br>VENDER</div>
        <div style="padding:12px">5.7</div>
        <div style="background:#00c853;padding:12px 18px;border-radius:10px"><b>{euro_comprar:.5f}</b><br>COMPRAR</div>
      </div>
      <div id="tv_euro"></div>
      <script src="https://s3.tradingview.com/tv.js"></script>
      <script>new TradingView.widget({{"autosize":true,"symbol":"OANDA:EURUSD","interval":"{tf}","timezone":"Europe/Zurich","theme":"dark","style":"1","locale":"es","container_id":"tv_euro","height":300}});</script>
    </div>
    <div style="background:#131729;border-radius:12px;padding:10px">
      <div style="text-align:left"><b>GOLD - {tf_label}</b><br>{oro:.2f}</div>
      <div style="display:flex;justify-content:center;gap:10px;margin:10px">
        <div style="background:#ff2d55;padding:12px 18px;border-radius:10px"><b>{oro_vender:.2f}</b><br>VENDER</div>
        <div style="padding:12px">0.32</div>
        <div style="background:#00c853;padding:12px 18px;border-radius:10px"><b>{oro_comprar:.2f}</b><br>COMPRAR</div>
      </div>
      <div id="tv_oro"></div>
      <script>new TradingView.widget({{"autosize":true,"symbol":"OANDA:XAUUSD","interval":"{tf}","timezone":"Europe/Zurich","theme":"dark","style":"1","locale":"es","container_id":"tv_oro","height":300}});</script>
    </div>
    </body>
    """
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
