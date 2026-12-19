# Chuleta: funciones, tipos, errores y módulos

## Funciones

| Qué quieres | Cómo |
|---|---|
| Definir y devolver un valor | `def importe(precio: float, cantidad: int) -> float:` y dentro `return precio * cantidad` |
| Valor por defecto | `def saludo(nombre: str = "cliente") -> str:` |
| Pasar argumentos por nombre | `contar(lista, minimo=2)` |
| Obligar a usar el nombre | `def enviar(texto: str, *, urgente: bool = False):` |
| Devolver sin imprimir | `return resultado`, y que quien llama decida si muestra algo |

Un valor por defecto que sea una lista o un diccionario se comparte entre llamadas. Usa `None` como valor por defecto y crea la lista dentro de la función cuando haga falta.

## Anotaciones de tipo

| Qué quieres | Cómo |
|---|---|
| Lista de textos | `list[str]` |
| Diccionario de texto a número | `dict[str, int]` |
| Valor que puede no existir | `str \| None` |
| Solo algunos valores permitidos | `Literal["urgente", "normal"]` |
| Comprobar los tipos sin ejecutar | `uv run ty check ficheros.py` |

Python no comprueba las anotaciones al ejecutar. Las comprueba una herramienta como `ty`.

## Excepciones

| Qué quieres | Cómo |
|---|---|
| Rodear lo que puede fallar | `try:` seguido de `except ValueError:` |
| Usar el error capturado | `except ValueError as error:` |
| Código que solo corre si no hubo error | `else:` |
| Código que corre siempre | `finally:` |
| Lanzar tu propio error | `raise ValueError("cantidad no válida")` |
| Conservar el error original | `raise ValueError("cantidad no válida") from error` |
| Error propio con nombre | `class PrecioInvalido(ValueError): ...` |

Evita `except:` y `except Exception:` salvo en el nivel más alto del programa. Esconden errores que no esperabas.

## Módulos

| Qué quieres | Cómo |
|---|---|
| Usar funciones de otro fichero | `from contar import contar` |
| Usar un paquete | `from buzon.datos import leer_csv` |
| Ejecutar un paquete como programa | `PYTHONPATH=carpeta uv run python -m buzon` |
| Código que solo corre al ejecutar el fichero | `if __name__ == "__main__":` |
| Revisar el estilo y los imports | `uv run ruff check .` |
