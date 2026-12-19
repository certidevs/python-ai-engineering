"""Solución de la práctica 1: importes de los pedidos.

    uv run python 02-funciones-tipos/practicas/soluciones/practica_1_resuelta.py
"""

import csv
from pathlib import Path

DATOS = Path(__file__).resolve().parents[3] / "datos"


def leer_lineas() -> list[dict[str, str]]:
    with open(DATOS / "lineas_pedido.csv", encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


def importe_linea(unidades: int, precio: float, descuento: float) -> float:
    return round(unidades * precio * (1 - descuento), 2)


def importe_pedido(lineas: list[dict[str, str]], pedido_id: str) -> float:
    total = 0.0
    for linea in lineas:
        if linea["pedido_id"] == pedido_id:
            total += importe_linea(int(linea["unidades"]), float(linea["precio"]), float(linea["descuento"]))
    return round(total, 2)


def lineas_con_descuento(lineas: list[dict[str, str]]) -> int:
    return sum(1 for linea in lineas if float(linea["descuento"]) > 0)


if __name__ == "__main__":
    lineas = leer_lineas()

    assert importe_linea(2, 10.0, 0.1) == 18.0, "Dos de 10 con el 10 % menos son 18"
    assert importe_linea(1, 219.0, 0.1) == 197.1, "Una chaqueta de 219 con el 10 % menos"

    assert importe_pedido(lineas, "52868") == 197.1, "El pedido 52868 tiene una sola línea"
    assert importe_pedido(lineas, "no existe") == 0, "Un pedido sin líneas suma 0"

    assert lineas_con_descuento(lineas) == 1651, "Revisa el mayor que cero"

    print("Práctica superada: importes de los pedidos")
