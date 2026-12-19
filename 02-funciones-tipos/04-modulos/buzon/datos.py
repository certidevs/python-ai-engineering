"""Lectura de los ficheros de la tienda."""

import csv


def leer_csv(ruta: str) -> list[dict[str, str]]:
    """Devuelve las filas de un CSV, cada una en un diccionario."""
    with open(ruta, encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))
