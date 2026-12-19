import json
import tracemalloc
from collections.abc import Iterator

RUTA = "datos/registro_2025.jsonl"


def leer_todo(ruta: str) -> list[dict]:
    """Lee el registro entero y lo devuelve en una lista."""
    with open(ruta, encoding="utf-8") as fichero:
        return [json.loads(linea) for linea in fichero]


def leer_uno_a_uno(ruta: str) -> Iterator[dict]:
    """Entrega las llamadas del registro de una en una."""
    with open(ruta, encoding="utf-8") as fichero:
        for linea in fichero:
            yield json.loads(linea)


for leer in (leer_todo, leer_uno_a_uno):
    tracemalloc.start()
    tokens = sum(llamada["salida"] for llamada in leer(RUTA))
    memoria = tracemalloc.get_traced_memory()[1] / 1_000_000
    tracemalloc.stop()
    print(f"{leer.__name__}: {tokens} tokens de salida, {memoria:.2f} MB de memoria")
