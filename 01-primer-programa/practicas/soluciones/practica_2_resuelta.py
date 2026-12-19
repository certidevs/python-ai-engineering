"""Solución de la práctica 2: categorías y textos.

    uv run python 01-primer-programa/practicas/soluciones/practica_2_resuelta.py
"""

import csv
from pathlib import Path

DATOS = Path(__file__).resolve().parents[3] / "datos"
SIGNOS = ".,;:!?¿¡()\"'"


def leer_mensajes() -> list[dict[str, str]]:
    with open(DATOS / "mensajes.csv", encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


def contar_categorias(mensajes: list[dict[str, str]]) -> dict[str, int]:
    conteo: dict[str, int] = {}
    for mensaje in mensajes:
        categoria = mensaje["categoria"]
        conteo[categoria] = conteo.get(categoria, 0) + 1
    return conteo


def pedido_citado(texto: str) -> str | None:
    for palabra in texto.split():
        limpia = palabra.strip(SIGNOS)
        if limpia.isdigit() and len(limpia) == 5:
            return limpia
    return None


def mensajes_largos(mensajes: list[dict[str, str]], minimo: int) -> list[str]:
    return [m["mensaje_id"] for m in mensajes if len(m["texto"]) >= minimo]


if __name__ == "__main__":
    mensajes = leer_mensajes()

    categorias = contar_categorias(mensajes)
    assert categorias == {"devolucion": 9, "envio": 9, "garantia": 8, "producto": 7, "cobro": 7}, categorias

    assert pedido_citado("Hola, el pedido 56128, por favor.") == "56128", "Quita las comas"
    assert pedido_citado("Son 1234 euros") is None, "Un número de cuatro cifras no es un pedido"
    assert pedido_citado("No cito ninguno") is None, "Sin número, None"

    assert mensajes_largos(mensajes, 120) == ["16"], "Revisa la longitud"

    print("Práctica superada: categorías y textos")
