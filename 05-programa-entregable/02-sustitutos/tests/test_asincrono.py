import httpx2


async def test_consulta_asincrona():
    entregado = httpx2.Response(200, json={"estado": "Entregado"})
    transporte = httpx2.MockTransport(lambda peticion: entregado)
    async with httpx2.AsyncClient(base_url="http://almacen", transport=transporte) as cliente:
        respuesta = await cliente.get("/pedidos/1")
    assert respuesta.json()["estado"] == "Entregado"
