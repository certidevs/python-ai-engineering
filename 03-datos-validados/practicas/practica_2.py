"""Práctica 2: ajustes y un registro en JSON Lines.

Completa `llamadas_por_modelo`, que cuenta las líneas de datos/registro_2025.jsonl
por modelo, y `resumen_json`, que escribe los ajustes como JSON.
Los ajustes llevan el prefijo PRACTICA_ (por ejemplo PRACTICA_NOMBRE_TIENDA) y el
margen debe estar entre 0 y 1.

    uv run python 03-datos-validados/practicas/practica_2.py
"""

import json
from pathlib import Path

from pydantic import Field, ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict

DATOS = Path(__file__).resolve().parents[2] / "datos"


class Ajustes(BaseSettings):
    """Lo que cambia de una tienda a otra. Se lee del entorno."""

    model_config = SettingsConfigDict(env_prefix="PRACTICA_", extra="ignore")

    nombre_tienda: str = "Brújula"
    margen_minimo: float = Field(default=0.2, ge=0, le=1)


def llamadas_por_modelo(ruta: Path) -> dict[str, int]:
    """Cuenta las líneas de un JSON Lines por el valor de su clave 'modelo'.

    Ignora las líneas vacías. Recorre el fichero línea a línea y usa json.loads.
    """
    raise NotImplementedError("Escribe llamadas_por_modelo")


def resumen_json(ajustes: Ajustes) -> str:
    """Un JSON con las claves 'tienda' (nombre_tienda) y 'margen_minimo'.

    Usa ensure_ascii=False para que la ñ y las tildes salgan tal cual, indent=2 y sort_keys=True.
    """
    raise NotImplementedError("Escribe resumen_json")


if __name__ == "__main__":
    assert Ajustes.model_fields["nombre_tienda"].default == "Brújula", "El nombre por defecto"

    try:
        Ajustes(margen_minimo=2)
    except ValidationError:
        pass
    else:
        raise AssertionError("Un margen de 2 no puede aceptarse")

    resumen = resumen_json(Ajustes(nombre_tienda="Brújula", margen_minimo=0.2))
    assert json.loads(resumen) == {"tienda": "Brújula", "margen_minimo": 0.2}, f"Revisa el JSON: {resumen}"
    assert '"Brújula"' in resumen, "Con ensure_ascii=False la ú no se escapa"

    llamadas = llamadas_por_modelo(DATOS / "registro_2025.jsonl")
    assert llamadas == {"claude-opus-5-5": 3631, "claude-haiku-5-5": 1682}, f"Revisa el conteo: {llamadas}"

    print("Práctica superada: ajustes y registro")
