"""Lo que cambia de un ordenador a otro, leído del entorno."""

from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Ajustes(BaseSettings):
    """Ajustes del buzón. Cada campo es una variable que empieza por BUZON_."""

    model_config = SettingsConfigDict(env_prefix="BUZON_", env_file=".env", extra="ignore")

    carpeta_datos: Path = Path("datos")
    limite: int = Field(default=10, ge=1)
    clave_api: SecretStr
