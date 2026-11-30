//@version=6
indicator("Robot Señal Raudy - GOLD y EURUSD", overlay=true)

// === TU ESTRATEGIA DE LA FOTO, JEFE ===
emaRapida = ta.ema(close, 9)
emaLenta = ta.ema(close, 21)
rsi = ta.rsi(close, 14)

// Línea azul de tu foto, jefe - resistencia y soporte
resistencia = ta.highest(high, 20)
soporte = ta.lowest(low, 20)

plot(resistencia, "Resistencia", color=color.blue, linewidth=2)
plot(soporte, "Soporte", color=color.blue, linewidth=2)
plot(emaRapida, "EMA 9", color=color.yellow, linewidth=1)

// === SEÑALES, JEFE ===
señalCompra = close > resistencia and emaRapida > emaLenta and rsi > 50
señalVenta = close < soporte and emaRapida < emaLenta and rsi < 50

// Flechas igual que en tu foto, jefe
plotshape(señalCompra, title="COMPRAR", location=location.belowbar, color=color.green, style=shape.labelup, text="COMPRAR", textcolor=color.white, size=size.large)
plotshape(señalVenta, title="VENDER", location=location.abovebar, color=color.red, style=shape.labeldown, text="VENDER", textcolor=color.white, size=size.large)

// Alertas para tu celular, jefe
alertcondition(señalCompra, title="Señal COMPRA", message="RAUDY: COMPRAR {{ticker}} en {{close}}")
alertcondition(señalVenta, title="Señal VENTA", message="RAUDY: VENDER {{ticker}} en {{close}}")
