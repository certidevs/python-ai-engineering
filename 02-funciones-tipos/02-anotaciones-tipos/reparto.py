from typing import Literal

Categoria = Literal["envio", "devolucion", "garantia", "producto", "cobro"]


def responsable(categoria: Categoria) -> str:
    """Dice qué equipo contesta cada categoría."""
    if categoria in ("envio", "devolucion"):
        return "almacén"
    if categoria == "garantia":
        return "taller"
    return "atención al cliente"


print(responsable("devolucion"))
print(responsable("devolución"))
