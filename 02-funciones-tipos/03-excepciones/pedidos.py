import csv


class PedidoNoEncontrado(Exception):
    """El número no corresponde a ningún pedido de la tienda."""


def leer_csv(ruta: str) -> list[dict[str, str]]:
    """Devuelve las filas de un CSV, cada una en un diccionario."""
    with open(ruta, encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


PEDIDOS = {pedido["pedido_id"]: pedido for pedido in leer_csv("datos/pedidos.csv")}


def pedido_obligatorio(pedido_id: str) -> dict[str, str]:
    """Devuelve un pedido o lanza PedidoNoEncontrado."""
    if pedido_id not in PEDIDOS:
        raise PedidoNoEncontrado(f"No existe el pedido {pedido_id}")
    return PEDIDOS[pedido_id]


for numero in ("56128", "65128"):
    try:
        pedido = pedido_obligatorio(numero)
    except PedidoNoEncontrado as error:
        print(error, "-> pide el número otra vez al cliente")
    else:
        print(pedido["pedido_id"], pedido["estado"], pedido["total"])

