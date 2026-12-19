# Leer y escribir JSON

Leer la respuesta de un envío, escribir JSON con `dumps` y añadir líneas a un registro. `seguimiento.py` lee `envio.json`, que está en esta carpeta; `contestados.py` escribe `contestados.jsonl` en la raíz.

Desde la raíz del repositorio:

```bash
uv run python 03-datos-validados/02-json/seguimiento.py
uv run python 03-datos-validados/02-json/aviso.py
uv run python 03-datos-validados/02-json/contestados.py
```
