# Registrar lo que ocurre

El registro con `logging`, que escribe `buzon.jsonl` en la raíz, y la consulta de las llamadas cortadas. `consultar.py` necesita la tienda de la lección de reintentos en marcha.

Desde la raíz del repositorio:

```bash
uv run python 05-programa-entregable/03-registro/cortadas.py
uv run python 05-programa-entregable/03-registro/consultar.py   # con la tienda en marcha
```
