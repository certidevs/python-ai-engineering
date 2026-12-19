"""Solución de la práctica 1: urgencias por canal.

    uv run python 01-primer-programa/practicas/soluciones/practica_1_resuelta.py
"""

import csv
from pathlib import Path

DATOS = Path(__file__).resolve().parents[3] / "datos"


def leer_mensajes() -> list[dict[str, str]]:
    with open(DATOS / "mensajes.csv", encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


def urgentes_por_canal(mensajes: list[dict[str, str]]) -> dict[str, int]:
    conteo: dict[str, int] = {}
    for mensaje in mensajes:
        canal = mensaje["canal"]
        conteo[canal] = conteo.get(canal, 0)
        if mensaje["urgencia"] == "alta":
            conteo[canal] += 1
    return conteo


def canal_con_mas_urgentes(conteo: dict[str, int]) -> str:
    return max(conteo, key=lambda canal: conteo[canal])


def sin_pedido(mensajes: list[dict[str, str]]) -> list[str]:
    return [mensaje["mensaje_id"] for mensaje in mensajes if mensaje["pedido_id"] == ""]


if __name__ == "__main__":
    mensajes = leer_mensajes()

    conteo = urgentes_por_canal(mensajes)
    assert conteo == {"Web": 1, "App": 3, "Correo": 3}, f"Revisa el conteo por canal: {conteo}"

    assert canal_con_mas_urgentes({"Web": 1, "App": 4, "Correo": 2}) == "App", "Con 4, App"
    assert canal_con_mas_urgentes(conteo) in {"App", "Correo"}, "App y Correo empatan con 3"

    assert sin_pedido(mensajes) == ["4", "8", "13", "17", "22", "26", "31", "36"], "Revisa sin_pedido"

    print("Práctica superada: urgencias por canal")
