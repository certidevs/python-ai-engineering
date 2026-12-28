import asyncio
import time

import httpx2

from buzon.datos import leer_csv

TIENDA = "http://127.0.0.1:8010"
PEDIDOS = [pedido["pedido_id"] for pedido in leer_csv("datos/pedidos.csv")[-20:]]


async def consultar(cliente, pedido_id: str, turno: asyncio.Semaphore) -> str:
    """Pregunta al almacén por un pedido cuando le toca."""
    async with turno:
        respuesta = await cliente.get(f"/pedidos/{pedido_id}")
    return respuesta.raise_for_status().json()["estado"]


async def medir(a_la_vez: int) -> None:
    turno = asyncio.Semaphore(a_la_vez)
    inicio = time.perf_counter()
    async with httpx2.AsyncClient(base_url=TIENDA, timeout=10) as cliente:
        tareas = [consultar(cliente, pedido_id, turno) for pedido_id in PEDIDOS]
        await asyncio.gather(*tareas)
    print(a_la_vez, "a la vez:", round(time.perf_counter() - inicio, 1), "s")


async def main() -> None:
    for a_la_vez in (2, 5, 10):
        await medir(a_la_vez)


asyncio.run(main())
