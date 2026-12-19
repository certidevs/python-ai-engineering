"""Enseña el buzón de la mañana. Uso: uv run python -m buzon"""

from rich.console import Console
from rich.table import Table

from buzon.datos import leer_csv
from buzon.reglas import es_urgente, ordenar


def main() -> None:
    mensajes = leer_csv("datos/mensajes.csv")
    tabla = Table(title=f"Buzón: {len(mensajes)} mensajes")
    for columna in ("Hora", "Categoría", "Mensaje"):
        tabla.add_column(columna, no_wrap=True)
    for mensaje in ordenar(mensajes)[:10]:
        estilo = "bold red" if es_urgente(mensaje) else None
        hora, texto = mensaje["fecha"][11:], mensaje["texto"][:60]
        tabla.add_row(hora, mensaje["categoria"], texto, style=estilo)
    Console().print(tabla)


if __name__ == "__main__":
    main()
