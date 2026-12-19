"""Práctica 1: lotes con un generador.

Un trabajo grande se parte en lotes para no cargar todo a la vez. Completa `lotes`,
que es un generador con yield, y `sumar_por_lote`, que suma cada lote usando `lotes`.

    uv run python 04-api-asincronia/practicas/practica_1.py
"""

from collections.abc import Iterator
from types import GeneratorType


def lotes(elementos: list[int], tamano: int) -> Iterator[list[int]]:
    """Entrega trozos de `tamano` elementos. El último puede tener menos. Usa yield."""
    raise NotImplementedError("Escribe lotes con yield")


def sumar_por_lote(elementos: list[int], tamano: int) -> list[int]:
    """La suma de cada lote, en el mismo orden. Usa lotes()."""
    raise NotImplementedError("Escribe sumar_por_lote")


if __name__ == "__main__":
    assert isinstance(lotes([1], 1), GeneratorType), "lotes tiene que ser un generador: usa yield"
    assert list(lotes(list(range(7)), 3)) == [[0, 1, 2], [3, 4, 5], [6]], "Revisa los trozos"
    assert list(lotes([], 2)) == [], "Sin elementos no hay lotes"

    assert sumar_por_lote(list(range(1, 11)), 4) == [10, 26, 19], "Revisa las sumas"

    print("Práctica superada: lotes con un generador")
