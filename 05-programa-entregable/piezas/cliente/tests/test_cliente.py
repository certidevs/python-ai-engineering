import logging

import httpx2
import pytest

from cliente import ClienteApi


def transporte_con(*secuencia):
    """Un servidor falso: contesta, en orden, lo que le pases. Las excepciones se lanzan."""
    cola = list(secuencia)

    def manejar(peticion: httpx2.Request) -> httpx2.Response:
        siguiente = cola.pop(0)
        if isinstance(siguiente, Exception):
            raise siguiente
        return siguiente

    return httpx2.MockTransport(manejar)


def cliente_de_prueba(*secuencia, intentos=4):
    esperas: list[float] = []
    cliente = ClienteApi(
        "http://api.local",
        transporte=transporte_con(*secuencia),
        intentos=intentos,
        esperar=esperas.append,
        azar=lambda: 0.0,
    )
    return cliente, esperas


def test_devuelve_el_json_a_la_primera():
    cliente, esperas = cliente_de_prueba(httpx2.Response(200, json={"estado": "En camino"}))
    assert cliente.get_json("/pedidos/1") == {"estado": "En camino"}
    assert esperas == []


def test_repite_un_503_y_despues_contesta():
    cliente, esperas = cliente_de_prueba(httpx2.Response(503), httpx2.Response(200, json={"ok": 1}))
    assert cliente.get_json("/x") == {"ok": 1}
    assert esperas == [1.0]


def test_cada_espera_es_mas_larga():
    cliente, esperas = cliente_de_prueba(
        httpx2.Response(503), httpx2.Response(503), httpx2.Response(503), httpx2.Response(200, json={})
    )
    cliente.get_json("/x")
    assert esperas == [1.0, 2.0, 4.0]


def test_hace_caso_a_retry_after():
    ocupado = httpx2.Response(429, headers={"Retry-After": "7"})
    cliente, esperas = cliente_de_prueba(ocupado, httpx2.Response(200, json={}))
    cliente.get_json("/x")
    assert esperas == [7.0]


def test_un_corte_de_red_tambien_se_repite():
    cliente, esperas = cliente_de_prueba(httpx2.ReadTimeout("sin respuesta"), httpx2.Response(200, json={"ok": 1}))
    assert cliente.get_json("/x") == {"ok": 1}
    assert len(esperas) == 1


def test_se_rinde_y_deja_el_ultimo_error():
    cliente, esperas = cliente_de_prueba(httpx2.Response(503), httpx2.Response(503), intentos=2)
    with pytest.raises(httpx2.HTTPStatusError, match="503"):
        cliente.get_json("/x")
    assert len(esperas) == 1


def test_un_404_no_se_repite():
    cliente, esperas = cliente_de_prueba(httpx2.Response(404), httpx2.Response(200, json={}))
    with pytest.raises(httpx2.HTTPStatusError, match="404"):
        cliente.get_json("/x")
    assert esperas == []


def test_apunta_cada_reintento_en_el_registro(caplog):
    caplog.set_level(logging.WARNING, logger="cliente")
    cliente, _ = cliente_de_prueba(httpx2.Response(503), httpx2.Response(200, json={}))
    cliente.get_json("/pedidos/7")
    avisos = [registro.getMessage() for registro in caplog.records if registro.levelno == logging.WARNING]
    assert len(avisos) == 1
    assert avisos[0].startswith("/pedidos/7: intento 1 fallido")


def test_necesita_al_menos_un_intento():
    with pytest.raises(ValueError):
        ClienteApi("http://api.local", intentos=0)
