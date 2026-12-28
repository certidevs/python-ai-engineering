# Chuleta: pytest, logging, Typer, Git y uv

## pytest

| Qué quieres | Cómo |
|---|---|
| Escribir una prueba | `def test_urgente():` con un `assert` dentro |
| Probar varios casos | `@pytest.mark.parametrize("entrada, esperado", [...])` |
| Comprobar que falla | `with pytest.raises(ValueError, match="no válida"):` |
| Usar un directorio temporal | `def test_guardar(tmp_path):` |
| Cambiar una variable de entorno | `monkeypatch.setenv("BUZON_CLAVE_API", "prueba")` |
| Cambiar una función por otra | `monkeypatch.setattr(modulo, "funcion", falsa)` |
| Revisar los mensajes de log | `caplog.records` dentro de la prueba |
| Probar una función asíncrona | `async def test_pedir():` (el modo automático está en `pyproject.toml`) |
| Ejecutar una carpeta | `uv run pytest 05-programa-entregable/01-pytest/tests` |
| Ejecutar una prueba concreta | `uv run pytest tests/test_reglas.py::test_urgente` |

## Logging

| Qué quieres | Cómo |
|---|---|
| Logger del módulo | `logger = logging.getLogger(__name__)` |
| Avisar | `logger.warning("reintento %s", intento)` |
| Registrar un error con su traza | `logger.exception("no se pudo guardar")` dentro de un `except` |
| Configurar el nivel | `logging.basicConfig(level=logging.INFO)` |

Pasa los datos como argumentos del mensaje, no con f-strings: el texto solo se construye si el nivel lo muestra.

## Typer

| Qué quieres | Cómo |
|---|---|
| Crear la aplicación | `app = typer.Typer()` y `@app.command()` encima de cada función |
| Opción con nombre | `limite: int = typer.Option(10, "--limite")` |
| Argumento obligatorio | `ruta: Path = typer.Argument(...)` |
| Salir con código de error | `raise typer.Exit(code=1)` |
| Probar la orden sin terminal | `CliRunner().invoke(app, ["revisar", "datos.jsonl"])` y luego `resultado.exit_code` |

## Git

| Qué quieres | Cómo |
|---|---|
| Ver qué ha cambiado | `git status` y `git diff` |
| Preparar un cambio | `git add ruta/del/fichero.py` |
| Guardar el cambio | `git commit -m "Añade la validación de fechas"` |
| Ver el historial corto | `git log --oneline` |
| Deshacer un cambio sin confirmar | `git restore ruta/del/fichero.py` |
| Ver lo que cambió un commit | `git show <sha>` |

Revisa siempre el `git diff` antes de aceptar un cambio que haya escrito un asistente.

## uv

| Qué quieres | Cómo |
|---|---|
| Crear un proyecto | `uv init` |
| Añadir una dependencia | `uv add httpx2` |
| Añadir una dependencia solo para desarrollo | `uv add --dev pytest` |
| Instalar lo que fija `uv.lock` | `uv sync` |
| Ejecutar un programa dentro del entorno | `uv run python fichero.py` |
| Ejecutar las pruebas | `uv run pytest` |
| Regenerar el fichero de bloqueo | `uv lock` |
