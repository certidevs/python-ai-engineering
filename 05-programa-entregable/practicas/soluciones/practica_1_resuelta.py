"""Solución de la práctica 1: apuntes de un registro.

    uv run python 05-programa-entregable/practicas/soluciones/practica_1_resuelta.py
"""

import json

LINEAS = [
    '{"hora": "2026-01-02T08:12:00", "nivel": "INFO", "modulo": "buzon.red", "mensaje": "Pedido 56266: en camino"}',
    '{"hora": "2026-01-02T08:13:00", "nivel": "WARNING", "modulo": "buzon.red", "mensaje": "intento 1: HTTPStatusError"}',
    '{"hora": "2026-01-02T08:14:00", "nivel": "ERROR", "modulo": "consultar", "mensaje": "Sin datos del pedido 99999"}',
    "",
    '{"hora": "2026-01-02T09:00:00", "nivel": "ERROR", "modulo": "buzon.red", "mensaje": "Sin respuesta"}',
    '{"hora": "2026-01-02T09:05:00", "nivel": "INFO", "modulo": "consultar", "mensaje": "Pedido 56243: entregado"}',
]


def contar_niveles(lineas: list[str]) -> dict[str, int]:
    conteo: dict[str, int] = {}
    for linea in lineas:
        if linea.strip():
            nivel = json.loads(linea)["nivel"]
            conteo[nivel] = conteo.get(nivel, 0) + 1
    return conteo


def modulos_con_error(lineas: list[str]) -> list[str]:
    modulos = {json.loads(linea)["modulo"] for linea in lineas if linea.strip() and json.loads(linea)["nivel"] == "ERROR"}
    return sorted(modulos)


if __name__ == "__main__":
    assert contar_niveles(LINEAS) == {"INFO": 2, "WARNING": 1, "ERROR": 2}, "Revisa el conteo"
    assert modulos_con_error(LINEAS) == ["buzon.red", "consultar"], "Revisa los módulos con error"
    assert json.loads(LINEAS[0])["modulo"] == "buzon.red", "Cada línea es un objeto JSON"

    print("Práctica superada: apuntes de un registro")
