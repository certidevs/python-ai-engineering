import asyncio
import time

import httpx2

from buzon.datos import leer_csv

TIENDA = "http://127.0.0.1:8010"
PEDIDOS = [pedido["pedido_id"] for pedido in leer_csv("datos/pedidos.csv")[-20:]]


async def consultar(cliente: httpx2.AsyncClient, pedido_id: str) -> str:
    """Pregunta al almacén por un pedido."""
    respuesta = await cliente.get(f"/pedidos/{pedido_id}")
    return respuesta.raise_for_status().json()["estado"]


async def main() -> None:
    async with httpx2.AsyncClient(base_url=TIENDA, timeout=10) as cliente:
        tareas = [consultar(cliente, pedido_id) for pedido_id in PEDIDOS]
        estados = await asyncio.gather(*tareas)
    print(len(estados), "pedidos. Los tres primeros:", estados[:3])


inicio = time.perf_counter()
asyncio.run(main())
print("En total:", round(time.perf_counter() - inicio, 1), "s")
