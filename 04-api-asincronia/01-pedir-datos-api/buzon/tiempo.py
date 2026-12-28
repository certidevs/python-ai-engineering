"""Qué tiempo hizo en un sitio un día que ya ha pasado."""

from datetime import date

import httpx2
from pydantic import BaseModel

ARCHIVO = "https://archive-api.open-meteo.com/v1/archive"


class Diario(BaseModel):
    """Un valor por cada día pedido."""

    temperature_2m_min: list[float]
    snowfall_sum: list[float]


class RespuestaTiempo(BaseModel):
    """La parte de la respuesta que usamos."""

    daily: Diario


def tiempo_del_dia(latitud: float, longitud: float, dia: date) -> tuple[float, float]:
    """Devuelve la temperatura mínima, en grados, y la nieve caída, en centímetros."""
    respuesta = httpx2.get(
        ARCHIVO,
        params={
            "latitude": latitud,
            "longitude": longitud,
            "start_date": dia.isoformat(),
            "end_date": dia.isoformat(),
            "daily": "temperature_2m_min,snowfall_sum",
            "timezone": "Europe/Madrid",
        },
        timeout=10,
    )
    respuesta.raise_for_status()
    diario = RespuestaTiempo.model_validate_json(respuesta.text).daily
    return diario.temperature_2m_min[0], diario.snowfall_sum[0]
