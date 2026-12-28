"""Peticiones a la tienda que aguantan los fallos pasajeros."""

import logging
import random
import time

import httpx2

logger = logging.getLogger(__name__)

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


def pedir(cliente: httpx2.Client, ruta: str, intentos: int = 4) -> dict:
    """Pide un dato a la tienda y repite si el fallo puede pasarse solo."""
    for intento in range(1, intentos + 1):
        try:
            return cliente.get(ruta).raise_for_status().json()
        except httpx2.HTTPError as error:
            if intento == intentos or not se_pasa_solo(error):
                raise
            segundos = espera(error, intento)
            fallo = type(error).__name__
            logger.warning("%s, intento %s: %s. Espero %.1f s", ruta, intento, fallo, segundos)
            time.sleep(segundos)
    raise ValueError("intentos tiene que ser 1 o más")
