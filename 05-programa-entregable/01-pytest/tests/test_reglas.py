import pytest

from buzon.reglas import ordenar


@pytest.fixture
def mensajes():
    """Tres mensajes desordenados, con un urgente que llegó el último."""
    return [
        {"mensaje_id": "1", "fecha": "2026-01-02 09:40", "urgencia": "normal"},
        {"mensaje_id": "2", "fecha": "2026-01-02 08:12", "urgencia": "normal"},
        {"mensaje_id": "3", "fecha": "2026-01-02 10:05", "urgencia": "alta"},
    ]


def test_primero_los_urgentes_y_luego_por_hora(mensajes):
    assert [mensaje["mensaje_id"] for mensaje in ordenar(mensajes)] == ["3", "2", "1"]


def test_no_toca_la_lista_original(mensajes):
    ordenar(mensajes)
    assert mensajes[0]["mensaje_id"] == "1"


def test_sin_mensajes():
    assert ordenar([]) == []
