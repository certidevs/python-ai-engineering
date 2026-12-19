import httpx

from buzon.red import pedir

try:
    print("Pedido 56266:", pedir("/pedidos/56266")["estado"])
except httpx.HTTPError as error:
    print("Pedido 56266: sin datos del almacén, se consulta más tarde")
    print("Motivo:", type(error).__name__, error)
