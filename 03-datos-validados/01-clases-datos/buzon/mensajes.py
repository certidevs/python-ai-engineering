"""Qué es un mensaje de un cliente."""

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum


class Canal(StrEnum):
    """Por dónde ha llegado el mensaje."""

    WEB = "Web"
    APP = "App"
    CORREO = "Correo"


@dataclass(frozen=True)
class Mensaje:
    """Un mensaje de un cliente."""

    mensaje_id: int
    recibido: datetime
    canal: Canal
    texto: str
    urgencia: str
    pedido_id: str | None = None

    @property
    def hora(self) -> str:
        """La hora de llegada, para enseñarla."""
        return f"{self.recibido:%H:%M}"

    def es_urgente(self) -> bool:
        """Dice si corre prisa."""
        return self.urgencia == "alta"


def desde_fila(fila: dict[str, str]) -> Mensaje:
    """Convierte una fila de mensajes.csv en un Mensaje."""
    return Mensaje(
        mensaje_id=int(fila["mensaje_id"]),
        recibido=datetime.fromisoformat(fila["fecha"]),
        canal=Canal(fila["canal"]),
        texto=fila["texto"],
        urgencia=fila["urgencia"],
        pedido_id=fila["pedido_id"] or None,
    )
