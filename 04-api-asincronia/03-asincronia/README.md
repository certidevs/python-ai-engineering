# Varias esperas a la vez

Veinte consultas a la tienda: una a una, a la vez y con tope. Necesitan la tienda de la lección anterior en marcha; `sin_await.py` no.

Desde la raíz del repositorio:

```bash
uv run python 04-api-asincronia/03-asincronia/uno_a_uno.py
uv run python 04-api-asincronia/03-asincronia/a_la_vez.py
uv run python 04-api-asincronia/03-asincronia/con_tope.py
uv run python 04-api-asincronia/03-asincronia/fallos_a_la_vez.py
uv run python 04-api-asincronia/03-asincronia/sin_await.py
```
