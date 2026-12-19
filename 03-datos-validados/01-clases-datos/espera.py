from datetime import datetime

from buzon.datos import leer_csv
from buzon.mensajes import desde_fila

mensajes = [desde_fila(fila) for fila in leer_csv("datos/mensajes.csv")]

cuarto = mensajes[3]
print(cuarto)
print(cuarto.hora, cuarto.canal, cuarto.es_urgente())

ahora = datetime(2026, 1, 2, 12, 30)
for mensaje in mensajes:
    if mensaje.es_urgente():
        print(mensaje.mensaje_id, "lleva esperando", ahora - mensaje.recibido)
