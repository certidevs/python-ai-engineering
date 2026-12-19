# Claves y ajustes fuera del código

Ajustes leídos del entorno o de un `.env`, con la clave en `SecretStr` para que no salga por pantalla. Basta con la variable `BUZON_CLAVE_API`; `.env.example` lista los nombres.

Desde la raíz del repositorio:

```bash
BUZON_CLAVE_API=clave-de-prueba uv run python 03-datos-validados/05-configuracion/arranque.py
```
