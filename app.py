//@version=6
indicator("Señal Oro Jefe - EMA + RSI", overlay=true)

// === CONFIGURACION, JEFE ===
emaRapida = input.int(9, "EMA Rapida")
emaLenta = input.int(21, "EMA Lenta")
rsiPeriodo = input.int(14, "RSI Periodo")
rsiCompra = input.int(30, "RSI Sobreventa")
rsiVenta = input.int(70, "RSI Sobrecompra")

// === INDICADORES, JEFE ===
ema9 = ta.ema(close, emaRapida)
ema21 = ta.ema(close, emaLenta)
rsi = ta.rsi(close, rsiPeriodo)
ema200 = ta.ema(close, 200)

// === SEÑALES, JEFE ===
// COMPRA: EMA 9 cruza arriba de EMA 21 + RSI no muy alto + precio arriba de EMA 200
compra = ta.crossover(ema9, ema21) and rsi < 65 and close > ema200
// VENTA: EMA 9 cruza abajo de EMA 21 + RSI no muy bajo
venta = ta.crossunder(ema9, ema21) and rsi > 35

// === DIBUJAR EN GRAFICO, JEFE ===
plot(ema9, color=color.new(color.green, 0), title="EMA 9")
plot(ema21, color=color.new(color.red, 0), title="EMA 21")
plot(ema200, color=color.new(color.blue, 0), title="EMA 200")

plotshape(compra, title="COMPRA", location=location.belowbar, color=color.green, style=shape.labelup, text="COMPRA", textcolor=color.white, size=size.small)
plotshape(venta, title="VENTA", location=location.abovebar, color=color.red, style=shape.labeldown, text="VENTA", textcolor=color.white, size=size.small)

// === ALERTA, JEFE ===
alertcondition(compra, title="Alerta COMPRA Oro", message="JEFE! COMPRA ORO AHORA!")
alertcondition(venta, title="Alerta VENTA Oro", message="JEFE! VENTA ORO AHORA!")
