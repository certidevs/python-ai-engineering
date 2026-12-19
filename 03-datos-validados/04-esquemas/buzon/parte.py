"""El parte de la mañana: qué ha entrado y quién tiene que contestarlo."""

from typing import Literal

from pydantic import BaseModel, Field


class Ficha(BaseModel):
    """Lo que se sabe de un mensaje después de leerlo."""

    mensaje_id: int
    categoria: Literal["envio", "devolucion", "garantia", "producto", "cobro"]
    urgente: bool = Field(description="True si el cliente necesita una respuesta hoy")
    pedido_id: str | None = Field(default=None, description="Cinco cifras, solo si lo cita")


class Parte(BaseModel):
    """Todas las fichas de una mañana."""

    fecha: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$")
    fichas: list[Ficha]
