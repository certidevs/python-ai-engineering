# Módulo 5. Un programa que se puede entregar

Pruebas con pytest, sustitutos, registro, línea de órdenes y un modelo que encaja en el programa. Las piezas de la carpeta `piezas/` son para llevarse a otros proyectos.

## Lecciones

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Pruebas con pytest | `01-pytest` | tests del clasificador, las reglas y el formulario |
| Probar sin llamar a la API | `02-sustitutos` | tests de red, de ajustes y de asincronía |
| Registrar lo que ocurre | `03-registro` | consultar.py, cortadas.py |
| Tu programa como una orden | `04-linea-ordenes` | buzon/ordenes.py y tests/ |
| Git y un asistente de código | Sin carpeta | Sin código que ejecutar: se practica sobre tu propio proyecto |
| Dónde encaja un modelo | `06-del-buzon-al-modelo` | medir.py, nuevos.py, tests/ |

## Extras

- `practicas/`: dos prácticas nuevas con su enunciado y sus comprobaciones. Las comprobaciones fallan hasta que escribes la función. Las soluciones están en `practicas/soluciones/`.
- Práctica 1: apuntes de un registro.
- Práctica 2: una orden para contar urgentes.
- `chuleta.md`: pytest, logging, Typer, Git y uv.
- `piezas/`: un cliente de API con reintentos y registro, y un evaluador de clasificadores. Cada una tiene sus pruebas, sin red.

## Pruebas

Cada carpeta se ejecuta por separado con `uv run pytest <carpeta>`:

- `01-pytest/tests`
- `02-sustitutos/tests`
- `04-linea-ordenes/tests`
- `06-del-buzon-al-modelo/tests`
- `piezas/cliente/tests`
- `piezas/evaluador/tests`
