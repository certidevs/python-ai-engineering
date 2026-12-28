import asyncio

import httpx2

TIENDA = "http://127.0.0.1:8010"
PEDIDOS = ["56266", "99999", "56243"]


async def consultar(cliente: httpx2.AsyncClient, pedido_id: str) -> str:
    respuesta = await cliente.get(f"/pedidos/{pedido_id}")
    return respuesta.raise_for_status().json()["estado"]


async def por_separado() -> None:
    """Cada pedido por su cuenta: un fallo no afecta a los demás."""
    async with httpx2.AsyncClient(base_url=TIENDA, timeout=10) as cliente:
        tareas = [consultar(cliente, pedido_id) for pedido_id in PEDIDOS]
        resultados = await asyncio.gather(*tareas, return_exceptions=True)
    for pedido_id, resultado in zip(PEDIDOS, resultados):
        print(pedido_id, "FALLO" if isinstance(resultado, Exception) else resultado)


async def todo_o_nada() -> None:
    """Si uno falla, se cancelan los demás."""
    async with httpx2.AsyncClient(base_url=TIENDA, timeout=10) as cliente:
        async with asyncio.TaskGroup() as grupo:
            tareas = [grupo.create_task(consultar(cliente, pedido)) for pedido in PEDIDOS]
    print([tarea.result() for tarea in tareas])


asyncio.run(por_separado())
try:
    asyncio.run(todo_o_nada())
except* httpx2.HTTPStatusError as errores:
    print("Cancelado todo por", len(errores.exceptions), "fallo")
