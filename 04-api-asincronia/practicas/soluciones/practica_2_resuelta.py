"""Solución de la práctica 2: estados a la vez, con tope.

    uv run python 04-api-asincronia/practicas/soluciones/practica_2_resuelta.py
"""

import asyncio

import httpx2

EN_CURSO = 0
MAXIMO = 0


async def estados(pedido_ids: list[str], cliente: httpx2.AsyncClient, a_la_vez: int) -> dict[str, str]:
    turno = asyncio.Semaphore(a_la_vez)

    async def pedir(pedido_id: str) -> tuple[str, str]:
        async with turno:
            respuesta = await cliente.get(f"/pedidos/{pedido_id}")
        return pedido_id, respuesta.raise_for_status().json()["estado"]

    pares = await asyncio.gather(*(pedir(pedido_id) for pedido_id in pedido_ids))
    return dict(pares)


async def manejador(peticion: httpx2.Request) -> httpx2.Response:
    global EN_CURSO, MAXIMO
    EN_CURSO += 1
    MAXIMO = max(MAXIMO, EN_CURSO)
    await asyncio.sleep(0)
    EN_CURSO -= 1
    pedido_id = peticion.url.path.rsplit("/", 1)[-1]
    return httpx2.Response(200, json={"estado": f"estado {pedido_id}"})


async def comprobar() -> None:
    transporte = httpx2.MockTransport(manejador)
    async with httpx2.AsyncClient(base_url="http://tienda", transport=transporte) as cliente:
        resultado = await estados(["1", "2", "3", "4", "5"], cliente, 2)
    assert resultado == {str(n): f"estado {n}" for n in range(1, 6)}, f"Revisa los estados: {resultado}"
    assert MAXIMO == 2, f"El máximo de peticiones a la vez ha sido {MAXIMO} y tenía que ser 2"
    print("Práctica superada: estados a la vez, con tope")


if __name__ == "__main__":
    asyncio.run(comprobar())
