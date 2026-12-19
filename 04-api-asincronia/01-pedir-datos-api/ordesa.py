from datetime import date

from buzon.tiempo import tiempo_del_dia

minima, nieve = tiempo_del_dia(42.65, -0.03, date(2025, 12, 21))
print(f"Ordesa, 21 de diciembre: {minima} °C de mínima y {nieve} cm de nieve")
