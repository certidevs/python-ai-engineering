import asyncio


async def estado(pedido_id: str) -> str:
    await asyncio.sleep(1)
    return "En camino"


async def main() -> None:
    respuesta = estado("56266")
    print(respuesta)


asyncio.run(main())
