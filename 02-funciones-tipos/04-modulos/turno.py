from buzon.datos import leer_csv
from buzon.reglas import es_urgente

mensajes = leer_csv("datos/mensajes.csv")
correos = [mensaje for mensaje in mensajes if mensaje["canal"] == "Correo"]
print(sum(es_urgente(mensaje) for mensaje in correos), "correos urgentes")
