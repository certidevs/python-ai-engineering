"""Práctica 1: pedidos validados.

Cada fila de datos/pedidos.csv debe pasar por el modelo Pedido. Las que no cumplen
se apartan con su motivo y el resto se usa para sumar importes por estado.
Completa `validar_pedidos` y `total_por_estado`.

    uv run python 03-datos-validados/practicas/practica_1.py
"""

import csv
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError

DATOS = Path(__file__).resolve().parents[2] / "datos"


class Pedido(BaseModel):
    """Un pedido de la tienda, tal como tiene que llegar."""

    pedido_id: str = Field(pattern=r"^\d{5}$")
    cliente: str = Field(min_length=1)
    ciudad: str
    estado: str
    total: float = Field(ge=0)


def leer_filas() -> list[dict[str, str]]:
    """Lee pedidos.csv. Este paso ya está hecho."""
    with open(DATOS / "pedidos.csv", encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


def validar_pedidos(filas: list[dict[str, str]]) -> tuple[list[Pedido], list[str]]:
    """Valida cada fila con Pedido.model_validate.

    Devuelve los pedidos válidos y, para cada fila rechazada, un texto con su
    pedido_id y el primer campo que falla, separados por ': ' (por ejemplo, '562: pedido_id').
    Usa try, except ValidationError y else.
    """
    raise NotImplementedError("Escribe validar_pedidos")


def total_por_estado(pedidos: list[Pedido], estado: str) -> float:
    """La suma de los totales de los pedidos con ese estado, con dos decimales."""
    raise NotImplementedError("Escribe total_por_estado")


if __name__ == "__main__":
    filas = leer_filas()
    validos, rechazados = validar_pedidos(filas)
    assert len(validos) == 3406, f"Deben ser 3406 pedidos válidos y son {len(validos)}"
    assert rechazados == [], f"No debería rechazarse ninguno: {rechazados[:3]}"
    assert total_por_estado(validos, "Entregado") == 440433.64, "Revisa la suma por estado"

    malas = [
        {"pedido_id": "562", "cliente": "Ana", "ciudad": "Oviedo", "estado": "Entregado", "total": "10"},
        {"pedido_id": "56266", "cliente": "Ana", "ciudad": "Oviedo", "estado": "Entregado", "total": "-5"},
        {"pedido_id": "56267", "cliente": "Luis", "ciudad": "Huesca", "estado": "En camino", "total": "12.5"},
    ]
    validos, rechazados = validar_pedidos(malas)
    assert len(validos) == 1 and validos[0].pedido_id == "56267", "Solo el último es válido"
    assert rechazados[0].startswith("562: pedido_id"), f"Motivo de la primera: {rechazados[0]}"
    assert rechazados[1].startswith("56266: total"), f"Motivo de la segunda: {rechazados[1]}"

    print("Práctica superada: pedidos validados")
