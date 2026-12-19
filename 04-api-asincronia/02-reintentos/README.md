# Reintentar cuando toca

`tienda_local.py` es una tienda de pruebas en tu ordenador que falla cuando quiere. Ejecútala en una terminal aparte y déjala abierta; las lecciones de asincronía, generadores y registro la usan. Con ella en marcha, `pedir()` reintenta lo que se puede repetir.

Desde la raíz del repositorio:

```bash
uv run python 04-api-asincronia/02-reintentos/tienda_local.py   # en otra terminal, déjala abierta
uv run python 04-api-asincronia/02-reintentos/probar_red.py
uv run python 04-api-asincronia/02-reintentos/avisar_encargada.py
uv run python 04-api-asincronia/02-reintentos/con_tenacity.py
```
