"""Solución de la práctica 2: precios que se pueden usar.

    uv run python 02-funciones-tipos/practicas/soluciones/practica_2_resuelta.py
"""


class PrecioInvalido(Exception):
    """El texto no es un precio que se pueda usar."""


def validar_precio(texto: str) -> float:
    try:
        precio = float(texto.strip().replace(",", "."))
    except ValueError as error:
        raise PrecioInvalido(f"{texto!r} no es un número") from error
    if precio <= 0:
        raise PrecioInvalido(f"{texto!r} no es mayor que cero")
    return precio


def precios_validos(textos: list[str]) -> tuple[list[float], list[str]]:
    validos: list[float] = []
    rechazados: list[str] = []
    for posicion, texto in enumerate(textos, start=1):
        try:
            precio = validar_precio(texto)
        except PrecioInvalido as error:
            rechazados.append(f"posición {posicion}: {error}")
        else:
            validos.append(precio)
    return validos, rechazados


def comprueba_error(funcion, texto: str) -> bool:
    try:
        funcion(texto)
    except PrecioInvalido:
        return True
    return False


if __name__ == "__main__":
    assert validar_precio("12,5") == 12.5, "La coma también vale"
    assert validar_precio(" 7.90 ") == 7.9, "Los espacios se quitan"
    assert comprueba_error(validar_precio, "-3"), "Un precio negativo se rechaza con PrecioInvalido"
    assert comprueba_error(validar_precio, "abc"), "Un texto que no es número se rechaza"
    assert comprueba_error(validar_precio, "0"), "El cero no es un precio que se pueda usar"

    validos, rechazados = precios_validos(["12,5", "-3", "abc", "7.90", ""])
    assert validos == [12.5, 7.9], f"Revisa los válidos: {validos}"
    assert len(rechazados) == 3, f"Deben rechazarse 3 y son {len(rechazados)}"
    assert rechazados[0].startswith("posición 2:"), "La primera rechazada es la de la posición 2"

    print("Práctica superada: precios que se pueden usar")
