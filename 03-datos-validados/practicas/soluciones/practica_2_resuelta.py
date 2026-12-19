"""Solución de la práctica 2: ajustes y un registro en JSON Lines.

    uv run python 03-datos-validados/practicas/soluciones/practica_2_resuelta.py
"""

import json
from pathlib import Path

from pydantic import Field, ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict

DATOS = Path(__file__).resolve().parents[3] / "datos"


class Ajustes(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="PRACTICA_", extra="ignore")

    nombre_tienda: str = "Brújula"
    margen_minimo: float = Field(default=0.2, ge=0, le=1)


def llamadas_por_modelo(ruta: Path) -> dict[str, int]:
    conteo: dict[str, int] = {}
    with open(ruta, encoding="utf-8") as fichero:
        for linea in fichero:
            if not linea.strip():
                continue
            modelo = json.loads(linea)["modelo"]
            conteo[modelo] = conteo.get(modelo, 0) + 1
    return conteo


def resumen_json(ajustes: Ajustes) -> str:
    datos = {"tienda": ajustes.nombre_tienda, "margen_minimo": ajustes.margen_minimo}
    return json.dumps(datos, ensure_ascii=False, indent=2, sort_keys=True)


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
