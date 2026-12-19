"""Práctica 1: importes de los pedidos.

Con las líneas de datos/lineas_pedido.csv, completa las tres funciones que dicen
NotImplementedError. Cada línea tiene unidades, precio y descuento (un decimal, 0.1 es el 10 %).
Anota los tipos y convierte los textos antes de calcular.

    uv run python 02-funciones-tipos/practicas/practica_1.py
"""

import csv
from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_lineas() -> list[dict[str, str]]:
    """Lee lineas_pedido.csv. Este paso ya está hecho."""
    with open(DATOS / "lineas_pedido.csv", encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


def importe_linea(unidades: int, precio: float, descuento: float) -> float:
    """Lo que cuesta una línea: unidades por precio, menos el descuento. Dos decimales."""
    raise NotImplementedError("Escribe importe_linea")


def importe_pedido(lineas: list[dict[str, str]], pedido_id: str) -> float:
    """Suma el importe de las líneas de ese pedido. Llama a importe_linea y convierte los textos."""
    raise NotImplementedError("Escribe importe_pedido")


def lineas_con_descuento(lineas: list[dict[str, str]]) -> int:
    """Cuántas líneas tienen un descuento mayor que cero."""
    raise NotImplementedError("Escribe lineas_con_descuento")


if __name__ == "__main__":
    lineas = leer_lineas()

    assert importe_linea(2, 10.0, 0.1) == 18.0, "Dos de 10 con el 10 % menos son 18"
    assert importe_linea(1, 219.0, 0.1) == 197.1, "Una chaqueta de 219 con el 10 % menos"

    assert importe_pedido(lineas, "52868") == 197.1, "El pedido 52868 tiene una sola línea"
    assert importe_pedido(lineas, "no existe") == 0, "Un pedido sin líneas suma 0"

    assert lineas_con_descuento(lineas) == 1651, "Revisa el mayor que cero"

    print("Práctica superada: importes de los pedidos")
