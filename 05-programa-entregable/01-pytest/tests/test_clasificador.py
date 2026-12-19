import pytest

from buzon.clasificador import clasificar

CASOS = [
    ("Me habéis cobrado dos veces el pedido 56135.", "cobro"),
    ("Necesito cambiar la dirección del pedido 56266.", "envio"),
    ("La cremallera se ha roto.", "garantia"),
    ("Me quedan pequeñas. ¿Puedo cambiarlas? El pedido es el 56128.", "devolucion"),
    ("¿Las botas Teide valen para crampones?", "producto"),
    ("He pedido una crema por error. ¿Puedo anular el pedido 56267?", "envio"),
]


@pytest.mark.parametrize(("texto", "esperada"), CASOS, ids=[caso[1] for caso in CASOS])
def test_cada_mensaje_va_a_su_equipo(texto, esperada):
    assert clasificar(texto) == esperada


def test_no_distingue_mayusculas():
    assert clasificar("ME HABÉIS COBRADO DE MÁS") == "cobro"
