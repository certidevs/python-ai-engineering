from buzon.datos import leer_csv
from buzon.reglas import es_urgente

mensajes = leer_csv("datos/mensajes.csv")


def por_canal(canal):
    return [m for m in mensajes if m["canal"] == canal and es_urgente(m)]


print(len(por_canal("Web")), "urgentes en la web")
