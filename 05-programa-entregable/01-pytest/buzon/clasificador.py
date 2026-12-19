"""A qué equipo va un mensaje, según las palabras que contiene."""

from typing import Literal

Categoria = Literal["envio", "devolucion", "garantia", "producto", "cobro"]

PALABRAS: list[tuple[Categoria, tuple[str, ...]]] = [
    ("cobro", ("€", "cobrado", "factura", "tarjeta", "descuento")),
    ("envio", ("envío", "paquete", "dirección", "anular")),
    ("garantia", ("roto", "garantía", "enciende")),
    ("devolucion", ("devol", "cambi", "talla")),
]


def clasificar(texto: str) -> Categoria:
    """Devuelve la primera categoría que tenga alguna de sus palabras en el texto."""
    texto = texto.lower()
    for categoria, palabras in PALABRAS:
        if any(palabra in texto for palabra in palabras):
            return categoria
    return "producto"
