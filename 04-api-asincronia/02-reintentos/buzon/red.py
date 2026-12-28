"""Peticiones a la tienda que aguantan los fallos pasajeros."""

import random
import time

import httpx2

TIENDA = "http://127.0.0.1:8010"


def se_pasa_solo(error: BaseException) -> bool:
    """Dice si la misma petición puede salir bien dentro de un rato."""
    if isinstance(error, httpx2.HTTPStatusError):
        return error.response.status_code in (429, 500, 502, 503, 504)
    return isinstance(error, httpx2.TransportError)


def espera(error: BaseException, intento: int) -> float:
    """Segundos hasta el próximo intento: los que pida la API, o cada vez más."""
    if isinstance(error, httpx2.HTTPStatusError) and "Retry-After" in error.response.headers:
        return float(error.response.headers["Retry-After"])
    return 2 ** (intento - 1) + random.random()


def pedir(ruta: str, intentos: int = 4) -> dict:
    """Pide un dato a la tienda y repite si el fallo puede pasarse solo."""
    for intento in range(1, intentos + 1):
        try:
            return httpx2.get(TIENDA + ruta, timeout=5).raise_for_status().json()
        except httpx2.HTTPError as error:
            if intento == intentos or not se_pasa_solo(error):
                raise
            segundos = espera(error, intento)
            print(f"Intento {intento} fallido. Espero {segundos:.1f} s")
            time.sleep(segundos)
    raise ValueError("intentos tiene que ser 1 o más")
