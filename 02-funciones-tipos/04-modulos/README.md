# Un proyecto con varios ficheros

El buzón como paquete `buzon/` con varios módulos y un `__main__.py`. `saludo.py` muestra lo que se imprime al importar; `turno.py` e `informe.py` usan el paquete.

Desde la raíz del repositorio:

```bash
uv run python 02-funciones-tipos/04-modulos/turno.py
uv run python 02-funciones-tipos/04-modulos/informe.py
PYTHONPATH=02-funciones-tipos/04-modulos uv run python -m buzon
```
