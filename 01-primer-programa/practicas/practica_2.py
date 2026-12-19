"""Práctica 2: categorías y textos.

Con los mensajes de datos/mensajes.csv, completa las tres funciones que dicen
NotImplementedError. Hace falta contar, recorrer palabras y limpiar textos.

    uv run python 01-primer-programa/practicas/practica_2.py
"""

import csv
from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "datos"
SIGNOS = ".,;:!?¿¡()\"'"


def leer_mensajes() -> list[dict[str, str]]:
    """Lee mensajes.csv. Este paso ya está hecho."""
    with open(DATOS / "mensajes.csv", encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


def contar_categorias(mensajes: list[dict[str, str]]) -> dict[str, int]:
    """Cuántos mensajes hay de cada categoría."""
    raise NotImplementedError("Escribe contar_categorias")


def pedido_citado(texto: str) -> str | None:
    """El primer número de cinco cifras que aparece en el texto, o None.

    Quita los signos de cada palabra con strip(SIGNOS) y mira con isdigit() y len().
    """
    raise NotImplementedError("Escribe pedido_citado")


def mensajes_largos(mensajes: list[dict[str, str]], minimo: int) -> list[str]:
    """Los mensaje_id, como texto, cuyo texto tiene al menos `minimo` caracteres."""
    raise NotImplementedError("Escribe mensajes_largos")


if __name__ == "__main__":
    mensajes = leer_mensajes()

    categorias = contar_categorias(mensajes)
    assert categorias == {"devolucion": 9, "envio": 9, "garantia": 8, "producto": 7, "cobro": 7}, categorias

    assert pedido_citado("Hola, el pedido 56128, por favor.") == "56128", "Quita las comas"
    assert pedido_citado("Son 1234 euros") is None, "Un número de cuatro cifras no es un pedido"
    assert pedido_citado("No cito ninguno") is None, "Sin número, None"

    assert mensajes_largos(mensajes, 120) == ["16"], "Revisa la longitud"

    print("Práctica superada: categorías y textos")
