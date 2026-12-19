"""Práctica 2: una orden para contar urgentes.

Con Typer, la orden `urgentes` cuenta los mensajes urgentes de datos/mensajes.csv.
La orden ya está hecha y llama a `contar_urgentes`: escríbelo tú.
Sin opción cuenta todos; con --canal, solo los de ese canal.

    uv run python 05-programa-entregable/practicas/practica_2.py
"""

import csv
from pathlib import Path

import typer
from typer.testing import CliRunner

DATOS = Path(__file__).resolve().parents[2] / "datos"
app = typer.Typer(add_completion=False)


def leer_mensajes() -> list[dict[str, str]]:
    """Lee mensajes.csv. Este paso ya está hecho."""
    with open(DATOS / "mensajes.csv", encoding="utf-8") as fichero:
        return list(csv.DictReader(fichero))


def contar_urgentes(mensajes: list[dict[str, str]], canal: str | None) -> int:
    """Cuántos mensajes tienen urgencia 'alta'. Si canal no es None, solo los de ese canal."""
    raise NotImplementedError("Escribe contar_urgentes")


@app.command()
def urgentes(canal: str | None = typer.Option(None, help="Solo los mensajes de este canal.")) -> None:
    """Dice cuántos mensajes corren prisa."""
    typer.echo(f"{contar_urgentes(leer_mensajes(), canal)} urgentes")


if __name__ == "__main__":
    mensajes = leer_mensajes()
    assert contar_urgentes(mensajes, None) == 7, "Son 7 urgentes en total"
    assert contar_urgentes(mensajes, "Correo") == 3, "Son 3 urgentes en el correo"
    assert contar_urgentes(mensajes, "Fax") == 0, "Un canal que no existe no tiene urgentes"

    resultado = CliRunner().invoke(app, ["--canal", "Correo"])
    assert resultado.exit_code == 0, resultado.output
    assert resultado.output.strip() == "3 urgentes", f"Revisa el texto: {resultado.output!r}"

    print("Práctica superada: orden para contar urgentes")
