"""Práctica 1: urgencias por canal.

La encargada quiere saber por dónde entran los mensajes que corren prisa. Con los
mensajes de datos/mensajes.csv, completa las funciones que dicen NotImplementedError.

Usa lo de la lección: bucles, diccionarios para contar y max con key.
Las comprobaciones están al final y fallan hasta que las funciones estén escritas.
Ejecútala desde la raíz del repositorio:

    uv run python 01-primer-programa/practicas/practica_1.py
"""

import csv
from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_mensajes() -> list[dict[str, str]]:
    """Lee mensajes.csv. Este paso ya está hecho."""
    with open(DATOS / "mensajes.csv", encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


def urgentes_por_canal(mensajes: list[dict[str, str]]) -> dict[str, int]:
    """Cuántos mensajes con urgencia 'alta' hay en cada canal.

    Un canal que aparece en la lista pero sin urgentes cuenta 0.
    """
    raise NotImplementedError("Escribe urgentes_por_canal: cuenta los 'alta' de cada canal")


def canal_con_mas_urgentes(conteo: dict[str, int]) -> str:
    """El nombre del canal con más urgentes. Usa max(conteo, key=...)."""
    raise NotImplementedError("Escribe canal_con_mas_urgentes")


def sin_pedido(mensajes: list[dict[str, str]]) -> list[str]:
    """Los mensaje_id, como texto, de los mensajes que no citan pedido, en su orden."""
    raise NotImplementedError("Escribe sin_pedido: los mensajes con pedido_id vacío")


if __name__ == "__main__":
    mensajes = leer_mensajes()

    conteo = urgentes_por_canal(mensajes)
    assert conteo == {"Web": 1, "App": 3, "Correo": 3}, f"Revisa el conteo por canal: {conteo}"

    assert canal_con_mas_urgentes({"Web": 1, "App": 4, "Correo": 2}) == "App", "Con 4, App"
    assert canal_con_mas_urgentes(conteo) in {"App", "Correo"}, "App y Correo empatan con 3"

    assert sin_pedido(mensajes) == ["4", "8", "13", "17", "22", "26", "31", "36"], "Revisa sin_pedido"

    print("Práctica superada: urgencias por canal")
