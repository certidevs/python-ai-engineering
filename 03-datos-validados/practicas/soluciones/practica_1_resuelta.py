"""Solución de la práctica 1: pedidos validados.

    uv run python 03-datos-validados/practicas/soluciones/practica_1_resuelta.py
"""

import csv
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError

DATOS = Path(__file__).resolve().parents[3] / "datos"


class Pedido(BaseModel):
    pedido_id: str = Field(pattern=r"^\d{5}$")
    cliente: str = Field(min_length=1)
    ciudad: str
    estado: str
    total: float = Field(ge=0)


def leer_filas() -> list[dict[str, str]]:
    with open(DATOS / "pedidos.csv", encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


def validar_pedidos(filas: list[dict[str, str]]) -> tuple[list[Pedido], list[str]]:
    validos: list[Pedido] = []
    rechazados: list[str] = []
    for fila in filas:
        try:
            pedido = Pedido.model_validate(fila)
        except ValidationError as error:
            campo = error.errors()[0]["loc"][0]
            rechazados.append(f"{fila.get('pedido_id', '')}: {campo}")
        else:
            validos.append(pedido)
    return validos, rechazados


def total_por_estado(pedidos: list[Pedido], estado: str) -> float:
    return round(sum(p.total for p in pedidos if p.estado == estado), 2)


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
