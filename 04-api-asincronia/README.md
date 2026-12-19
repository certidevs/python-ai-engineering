# Módulo 4. API, trozos y esperas

Peticiones HTTP con HTTPX, reintentos, asincronía y generadores. Las lecciones de reintentos y de asincronía usan una tienda de pruebas en tu ordenador.

## Lecciones

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Pedir datos a una API | `01-pedir-datos-api` | ruta.py, ordesa.py (necesitan internet) |
| Reintentar cuando toca | `02-reintentos` | tienda_local.py, probar_red.py, avisar_encargada.py, con_tenacity.py |
| Varias esperas a la vez | `03-asincronia` | uno_a_uno.py, a_la_vez.py, con_tope.py, fallos_a_la_vez.py, sin_await.py |
| Respuestas que llegan a trozos | `04-generadores` | cuenta.py, leer_registro.py, dos_veces.py, chat.py |

## Extras

- `practicas/`: dos prácticas nuevas con su enunciado y sus comprobaciones. Las comprobaciones fallan hasta que escribes la función. Las soluciones están en `practicas/soluciones/`.
- Práctica 1: lotes con un generador.
- Práctica 2: estados a la vez, con tope.
- `chuleta.md`: HTTP, reintentos, asincronía y generadores.
