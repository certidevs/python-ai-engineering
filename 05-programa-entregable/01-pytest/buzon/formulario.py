"""Envíos del formulario de la web: qué se acepta y qué se rechaza."""

from datetime import datetime

from pydantic import BaseModel, EmailStr, Field, ValidationError, field_validator

MOTIVOS = {
    "json_invalid": "la línea está cortada o mal escrita",
    "missing": "falta",
    "string_too_short": "está vacío",
    "less_than_equal": "es mayor que el máximo",
    "greater_than_equal": "es menor que el mínimo",
    "value_error": "no es válido",
}


class Envio(BaseModel):
    """Un envío del formulario."""

    id: int
    recibido: datetime
    nombre: str
    correo: EmailStr
    pedido_id: str | None = None
    texto: str = Field(min_length=1)
    valoracion: int | None = Field(default=None, ge=1, le=5)

    @field_validator("recibido", mode="before")
    @classmethod
    def fecha_espanola(cls, valor: object) -> object:
        """Entiende también las fechas escritas como 02/01/2026 08:52."""
        if isinstance(valor, str) and "/" in valor:
            return datetime.strptime(valor, "%d/%m/%Y %H:%M")
        return valor


def explicar(error: ValidationError) -> str:
    """Dice en una línea qué campos fallan y por qué."""
    partes = []
    for fallo in error.errors():
        campo = ".".join(str(parte) for parte in fallo["loc"]) or "envío"
        partes.append(f"{campo}: {MOTIVOS.get(fallo['type'], fallo['msg'])}")
    return "; ".join(partes)


def leer_envios(ruta: str) -> tuple[list[Envio], list[str]]:
    """Devuelve los envíos correctos y el motivo de los rechazados."""
    envios, rechazados = [], []
    with open(ruta, encoding="utf-8") as fichero:
        for numero, linea in enumerate(fichero, start=1):
            try:
                envios.append(Envio.model_validate_json(linea))
            except ValidationError as error:
                rechazados.append(f"Línea {numero}. {explicar(error)}")
    return envios, rechazados
