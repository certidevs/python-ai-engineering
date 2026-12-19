import csv


def leer_csv(ruta: str) -> list[dict[str, str]]:
    """Devuelve las filas de un CSV, cada una en un diccionario."""
    with open(ruta, encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


PEDIDOS = {pedido["pedido_id"]: pedido for pedido in leer_csv("datos/pedidos.csv")}


def buscar_pedido(pedido_id: str) -> dict[str, str] | None:
    """Busca un pedido por su número."""
    return PEDIDOS.get(pedido_id)


def estado_pedido(mensaje: dict[str, str]) -> str:
    """Dice en qué estado está el pedido de un mensaje."""
    pedido = buscar_pedido(mensaje["pedido_id"])
    if pedido is None:
        return "sin pedido"
    return pedido["estado"]


for mensaje in leer_csv("datos/mensajes.csv"):
    print(mensaje["mensaje_id"], estado_pedido(mensaje))
