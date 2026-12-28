"""Un cliente de API con reintentos y registro, listo para llevarse a otro proyecto.

Repite las peticiones que pueden salir bien a la siguiente vez (429, 5xx y cortes
de red), respeta Retry-After, espera cada vez más con un poco de azar y apunta cada
reintento en el registro. Los errores que no se arreglan repitiendo (400, 401, 404)
salen a la vez, sin esperas.
"""

import logging
import random
import time
from collections.abc import Callable
from types import TracebackType
from typing import Any

import httpx2

logger = logging.getLogger(__name__)
ESTADOS_REPETIBLES = frozenset({429, 500, 502, 503, 504})


class ClienteApi:
    """Pide JSON a una API. El transporte, las esperas y el azar se pueden cambiar."""

    def __init__(
        self,
        base_url: str,
        *,
        transporte: httpx2.BaseTransport | None = None,
        intentos: int = 4,
        esperar: Callable[[float], None] = time.sleep,
        azar: Callable[[], float] = random.random,
    ) -> None:
        if intentos < 1:
            raise ValueError("intentos tiene que ser 1 o más")
        self._cliente = httpx2.Client(base_url=base_url, transport=transporte, timeout=10)
        self._intentos = intentos
        self._esperar = esperar
        self._azar = azar

    def get_json(self, ruta: str) -> Any:
        """Devuelve el JSON de la respuesta, o lanza el último error si no se consigue."""
        for intento in range(1, self._intentos + 1):
            try:
                respuesta = self._cliente.get(ruta)
                respuesta.raise_for_status()
                return respuesta.json()
            except httpx2.HTTPError as error:
                if intento == self._intentos or not self._se_repite(error):
                    raise
                segundos = self._espera(error, intento)
                logger.warning(
                    "%s: intento %s fallido (%s). Espero %.1f s",
                    ruta,
                    intento,
                    type(error).__name__,
                    segundos,
                )
                self._esperar(segundos)

    def cerrar(self) -> None:
        self._cliente.close()

    def __enter__(self) -> "ClienteApi":
        return self

    def __exit__(
        self,
        tipo: type[BaseException] | None,
        valor: BaseException | None,
        traza: TracebackType | None,
    ) -> None:
        self.cerrar()

    @staticmethod
    def _se_repite(error: httpx2.HTTPError) -> bool:
        if isinstance(error, httpx2.HTTPStatusError):
            return error.response.status_code in ESTADOS_REPETIBLES
        return isinstance(error, httpx2.TransportError)

    def _espera(self, error: httpx2.HTTPError, intento: int) -> float:
        if isinstance(error, httpx2.HTTPStatusError) and "Retry-After" in error.response.headers:
            return float(error.response.headers["Retry-After"])
        return 2 ** (intento - 1) + self._azar()
