# Chuleta: clases de datos, JSON, Pydantic y ajustes

## Clases de datos

| Qué quieres | Cómo |
|---|---|
| Datos que no cambian | `@dataclass(frozen=True)` encima de la clase |
| Un conjunto cerrado de textos | `class Estado(StrEnum):` con `PENDIENTE = "pendiente"` |
| Un valor calculado a partir de otros | `@property` encima de un método |
| Comparar con el texto | `Estado.PENDIENTE == "pendiente"` da `True` |

## JSON

| Qué quieres | Cómo |
|---|---|
| Leer un texto JSON | `json.loads(texto)` |
| Leer un fichero JSON | `json.load(f)` |
| Escribir con acentos y sangría | `json.dumps(datos, ensure_ascii=False, indent=2)` |
| Añadir un registro por línea | `open(ruta, "a", encoding="utf-8")` y luego `f.write(json.dumps(fila, ensure_ascii=False) + "\n")` |
| Leer un registro por línea | `for linea in f:` y dentro `fila = json.loads(linea)` |

## Pydantic

| Qué quieres | Cómo |
|---|---|
| Definir un modelo | `class Envio(BaseModel):` con sus campos y tipos |
| Restringir un valor | `valoracion: int = Field(ge=0, le=10)` |
| Validar un diccionario | `Envio.model_validate(datos)` |
| Validar un texto JSON | `Envio.model_validate_json(texto)` |
| Ver qué ha fallado | `except ValidationError as error:` y luego `error.errors()` |
| Pasar a diccionario | `envio.model_dump()` |
| Describir el formato para otros programas | `Envio.model_json_schema()` |
| Validar un correo | `email: EmailStr` |
| Regla propia antes de convertir | `@field_validator("valoracion", mode="before")` |
| Guardar un dato sensible | `clave: SecretStr` y luego `clave.get_secret_value()` |

## Ajustes desde el entorno

| Qué quieres | Cómo |
|---|---|
| Leer variables con un prefijo | `class Ajustes(BaseSettings):` con `model_config = SettingsConfigDict(env_prefix="BUZON_")` |
| Leer también un fichero `.env` | `SettingsConfigDict(env_prefix="BUZON_", env_file=".env")` |
| Fallar al arrancar si falta algo | Un campo sin valor por defecto lanza error al crear `Ajustes()` |

Copia `.env.example` a `.env` y rellena los valores. El fichero `.env` no se sube al repositorio.
