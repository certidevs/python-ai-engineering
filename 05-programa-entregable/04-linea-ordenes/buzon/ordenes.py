"""Las órdenes del buzón."""

import json
from pathlib import Path
from typing import Annotated

import typer

from buzon.formulario import leer_envios
from buzon.pantalla import pintar_buzon

app = typer.Typer(help="El buzón de la tienda.", no_args_is_help=True, add_completion=False)


@app.command()
def hoy(
    limite: Annotated[int, typer.Option(help="Cuántos mensajes se enseñan.", min=1)] = 10,
) -> None:
    """Enseña los mensajes de hoy, los urgentes primero."""
    pintar_buzon(limite)


@app.command()
def revisar(
    fichero: Annotated[Path, typer.Argument(help="Envíos del formulario.", exists=True)],
    limite: Annotated[int, typer.Option(help="Cuántos rechazados se enseñan.", min=1)] = 10,
    como_json: Annotated[bool, typer.Option("--json", help="Salida para programas.")] = False,
) -> None:
    """Dice qué envíos se aceptan y por qué se rechazan los demás."""
    envios, rechazados = leer_envios(str(fichero))
    if como_json:
        resultado = {"aceptados": len(envios), "rechazados": rechazados}
        print(json.dumps(resultado, ensure_ascii=False))
    else:
        print(f"{len(envios)} aceptados y {len(rechazados)} rechazados")
        for motivo in rechazados[:limite]:
            print(" ", motivo)
    if rechazados:
        raise typer.Exit(code=1)
