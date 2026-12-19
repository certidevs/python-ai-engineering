# Del modelo al esquema JSON

El esquema JSON que genera Pydantic a partir de los modelos, y modelos dentro de modelos. `contacto.py` enseña la diferencia entre admitir `None` y poder omitir un campo.

Desde la raíz del repositorio:

```bash
uv run python 03-datos-validados/04-esquemas/esquema.py
uv run python 03-datos-validados/04-esquemas/parte_de_hoy.py
uv run python 03-datos-validados/04-esquemas/ver_ficha.py
uv run python 03-datos-validados/04-esquemas/contacto.py
```
