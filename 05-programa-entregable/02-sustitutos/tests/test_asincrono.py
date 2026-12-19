import httpx


async def test_consulta_asincrona():
    entregado = httpx.Response(200, json={"estado": "Entregado"})
    transporte = httpx.MockTransport(lambda peticion: entregado)
    async with httpx.AsyncClient(base_url="http://almacen", transport=transporte) as cliente:
        respuesta = await cliente.get("/pedidos/1")
    assert respuesta.json()["estado"] == "Entregado"
