"""Práctica 2: precios que se pueden usar.

Las cifras que escribe una persona a mano llegan con coma o con punto, a veces con
espacios y a veces mal. Completa `validar_precio` y `precios_validos`. Usa una
excepción propia, try y except, y no dejes que un precio malo pare el resto.

    uv run python 02-funciones-tipos/practicas/practica_2.py
"""


class PrecioInvalido(Exception):
    """El texto no es un precio que se pueda usar."""


def validar_precio(texto: str) -> float:
    """Convierte el texto en un número mayor que cero.

    Acepta coma o punto decimal y quita los espacios de los extremos.
    Si no es un número o no es mayor que cero, lanza PrecioInvalido.
    """
    raise NotImplementedError("Escribe validar_precio")


def precios_validos(textos: list[str]) -> tuple[list[float], list[str]]:
    """Los precios que se pueden usar y, para cada rechazado, 'posición N: motivo'.

    La posición empieza en 1. Usa try, except PrecioInvalido y else.
    """
    raise NotImplementedError("Escribe precios_validos")


def comprueba_error(funcion, texto: str) -> bool:
    """True si llamar a funcion(texto) lanza PrecioInvalido. Este paso ya está hecho."""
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
