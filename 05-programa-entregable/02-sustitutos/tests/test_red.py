import httpx
import pytest

from buzon.red import pedir

BIEN = httpx.Response(200, json={"estado": "En camino"})
CAIDO = httpx.Response(503)


@pytest.fixture
def esperas(monkeypatch):
    """Cambia la espera de verdad por una lista que las apunta."""
    apuntadas = []
    monkeypatch.setattr("buzon.red.time.sleep", apuntadas.append)
    return apuntadas


def almacen(*respuestas):
    """Un cliente que contesta, en orden, lo que le digas."""
    cola = list(respuestas)

    def contestar(peticion: httpx.Request) -> httpx.Response:
        siguiente = cola.pop(0)
        if isinstance(siguiente, Exception):
            raise siguiente
        return siguiente

    return httpx.Client(base_url="http://almacen", transport=httpx.MockTransport(contestar))


def test_dos_caidas_y_contesta(esperas):
    assert pedir(almacen(CAIDO, CAIDO, BIEN), "/pedidos/1") == {"estado": "En camino"}
    assert len(esperas) == 2


def test_cada_espera_es_mas_larga(esperas):
    pedir(almacen(CAIDO, CAIDO, CAIDO, BIEN), "/pedidos/1")
    assert esperas == sorted(esperas)


def test_hace_caso_a_la_api(esperas):
    ocupado = httpx.Response(429, headers={"Retry-After": "30"})
    pedir(almacen(ocupado, BIEN), "/pedidos/1")
    assert esperas == [30.0]


def test_se_rinde_al_tercer_intento(esperas):
    with pytest.raises(httpx.HTTPStatusError, match="503"):
        pedir(almacen(CAIDO, CAIDO, CAIDO, BIEN), "/pedidos/1", intentos=3)


def test_un_corte_de_red_tambien_se_repite(esperas):
    assert pedir(almacen(httpx.ReadTimeout("sin respuesta"), BIEN), "/pedidos/1")


def test_un_404_no_se_repite(esperas):
    with pytest.raises(httpx.HTTPStatusError, match="404"):
        pedir(almacen(httpx.Response(404), BIEN), "/pedidos/1")
    assert esperas == []
