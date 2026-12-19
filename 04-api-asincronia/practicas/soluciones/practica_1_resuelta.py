"""Solución de la práctica 1: lotes con un generador.

    uv run python 04-api-asincronia/practicas/soluciones/practica_1_resuelta.py
"""

from collections.abc import Iterator
from types import GeneratorType


def lotes(elementos: list[int], tamano: int) -> Iterator[list[int]]:
    for inicio in range(0, len(elementos), tamano):
        yield elementos[inicio : inicio + tamano]


def sumar_por_lote(elementos: list[int], tamano: int) -> list[int]:
    return [sum(lote) for lote in lotes(elementos, tamano)]


if __name__ == "__main__":
    assert isinstance(lotes([1], 1), GeneratorType), "lotes tiene que ser un generador: usa yield"
    assert list(lotes(list(range(7)), 3)) == [[0, 1, 2], [3, 4, 5], [6]], "Revisa los trozos"
    assert list(lotes([], 2)) == [], "Sin elementos no hay lotes"

    assert sumar_por_lote(list(range(1, 11)), 4) == [10, 26, 19], "Revisa las sumas"

    print("Práctica superada: lotes con un generador")
