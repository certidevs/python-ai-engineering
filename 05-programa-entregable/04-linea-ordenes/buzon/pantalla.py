"""Lo que se enseña en la terminal."""

from rich.console import Console
from rich.table import Table

from buzon.datos import leer_csv
from buzon.reglas import es_urgente, ordenar


def pintar_buzon(limite: int) -> None:
    """Dibuja los primeros mensajes, con los urgentes en rojo."""
    mensajes = leer_csv("datos/mensajes.csv")
    tabla = Table(title=f"Buzón: {len(mensajes)} mensajes")
    for columna in ("Hora", "Categoría", "Mensaje"):
        tabla.add_column(columna, no_wrap=True)
    for mensaje in ordenar(mensajes)[:limite]:
        estilo = "bold red" if es_urgente(mensaje) else None
        hora, texto = mensaje["fecha"][11:], mensaje["texto"][:60]
        tabla.add_row(hora, mensaje["categoria"], texto, style=estilo)
    Console().print(tabla)
