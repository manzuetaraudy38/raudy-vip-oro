//@version=6
strategy("Robot Raudy - GOLD y EURUSD", overlay=true, default_qty_type=strategy.percent_of_equity, default_qty_value=10)

// La línea azul que tú dibujas, jefe
resistencia = ta.highest(high, 20)
soporte = ta.lowest(low, 20)

plot(resistencia, color=color.blue, linewidth=2)
plot(soporte, color=color.blue, linewidth=2)

// Robot vende cuando rompe soporte, jefe
if close < soporte
    strategy.entry("VENTA", strategy.short)

// Robot compra cuando rompe resistencia, jefe
if close > resistencia
    strategy.entry("COMPRA", strategy.long)

// Salida rápida, jefe - no dejar perder mucho
strategy.exit("Salida", from_entry="VENTA", profit=100, loss=50)
strategy.exit("Salida2", from_entry="COMPRA", profit=100, loss=50)
