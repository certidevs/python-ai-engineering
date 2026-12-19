import csv


def leer_mensajes(ruta="datos/mensajes.csv"):
    """Devuelve los mensajes del fichero, cada uno en un diccionario."""
    with open(ruta, encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


def es_urgente(mensaje):
    """Dice si un mensaje corre prisa."""
    return mensaje["urgencia"] == "alta"


def ordenar(mensajes):
    """Pone los urgentes delante y, dentro de cada grupo, los ordena por hora."""
    return sorted(mensajes, key=lambda mensaje: (not es_urgente(mensaje), mensaje["fecha"]))


def hacer_resumen(mensajes, limite=3):
    """Escribe el recuento y los primeros mensajes en orden."""
    urgentes = [mensaje for mensaje in mensajes if es_urgente(mensaje)]
    lineas = [f"{len(mensajes)} mensajes, {len(urgentes)} urgentes"]
    for mensaje in ordenar(mensajes)[:limite]:
        hora = mensaje["fecha"][11:]
        lineas.append(f"  {hora} [{mensaje['urgencia']}] {mensaje['texto'][:60]}")
    return "\n".join(lineas)


mensajes = leer_mensajes()
print(hacer_resumen(mensajes))
for categoria in ("devolucion", "garantia"):
    grupo = [mensaje for mensaje in mensajes if mensaje["categoria"] == categoria]
    print(f"\n{categoria}: {hacer_resumen(grupo, limite=2)}")
