"""Práctica 1: apuntes de un registro.

El programa escribe un apunte por línea en JSON (como en la lección del registro).
Completa `contar_niveles`, que cuenta los apuntes de cada nivel, y `modulos_con_error`,
que dice qué módulos han dejado algún ERROR, sin repetir y ordenados.
Ignora las líneas vacías.

    uv run python 05-programa-entregable/practicas/practica_1.py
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
    """Cuántos apuntes hay de cada nivel. Cada línea es un objeto JSON con la clave 'nivel'."""
    raise NotImplementedError("Escribe contar_niveles")


def modulos_con_error(lineas: list[str]) -> list[str]:
    """Los módulos con algún apunte ERROR, sin repetir y en orden alfabético."""
    raise NotImplementedError("Escribe modulos_con_error")


if __name__ == "__main__":
    assert contar_niveles(LINEAS) == {"INFO": 2, "WARNING": 1, "ERROR": 2}, "Revisa el conteo"
    assert modulos_con_error(LINEAS) == ["buzon.red", "consultar"], "Revisa los módulos con error"
    assert json.loads(LINEAS[0])["modulo"] == "buzon.red", "Cada línea es un objeto JSON"

    print("Práctica superada: apuntes de un registro")
