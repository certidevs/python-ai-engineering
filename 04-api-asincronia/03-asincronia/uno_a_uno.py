import time

import httpx2

from buzon.datos import leer_csv

TIENDA = "http://127.0.0.1:8010"
PEDIDOS = [pedido["pedido_id"] for pedido in leer_csv("datos/pedidos.csv")[-20:]]

inicio = time.perf_counter()
estados = []
with httpx2.Client(base_url=TIENDA, timeout=10) as cliente:
    for pedido_id in PEDIDOS:
        respuesta = cliente.get(f"/pedidos/{pedido_id}").raise_for_status()
        estados.append(respuesta.json()["estado"])
print(len(estados), "pedidos en", round(time.perf_counter() - inicio, 1), "s")
