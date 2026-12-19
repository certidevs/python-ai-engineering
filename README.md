# Python para AI Engineering

Código, datos y prácticas del curso [Python para AI Engineering](https://certidevs.com/itinerarios/ai-engineering/) de CertiDevs. Cada lección tiene su carpeta con el código completo, y el hilo que recorre todo el curso es el buzón de Brújula: los mensajes de los clientes que aprenderás a leer, validar, probar y enviar a un modelo.

## Qué hay aquí

- El código de cada lección, dentro de la carpeta de su módulo.
- Los datos del buzón, que se descargan con un script.
- Dos prácticas por módulo, con sus soluciones.
- Una chuleta por módulo con la sintaxis que más cuesta recordar.
- Dos piezas reutilizables con sus pruebas: un cliente de API con reintentos y un evaluador de clasificadores.

## Empezar

Necesitas [uv](https://docs.astral.sh/uv/), que instala Python y las bibliotecas del proyecto.

```bash
uv sync
uv run python datos/descargar.py
```

El segundo comando descarga los datos del buzón en `datos/`.

## Cómo ejecutar

Ejecuta siempre desde la raíz del repositorio, porque las rutas como `datos/` se miran desde ahí:

```bash
uv run python 01-primer-programa/01-primer-programa/buzon.py
```

## Módulos

| Módulo | Lecciones con carpeta | Prácticas | Chuleta |
|---|---|---|---|
| [1. Un programa que lee mensajes](01-primer-programa/README.md) | 4 | 2 | [chuleta](01-primer-programa/chuleta.md) |
| [2. Funciones, tipos y errores](02-funciones-tipos/README.md) | 4 | 2 | [chuleta](02-funciones-tipos/chuleta.md) |
| [3. Datos en los que se puede confiar](03-datos-validados/README.md) | 5 | 2 | [chuleta](03-datos-validados/chuleta.md) |
| [4. API, trozos y esperas](04-api-asincronia/README.md) | 4 | 2 | [chuleta](04-api-asincronia/chuleta.md) |
| [5. Un programa que se puede entregar](05-programa-entregable/README.md) | 5 | 2 | [chuleta](05-programa-entregable/chuleta.md) |

La lección de Git del módulo 5 no tiene carpeta, porque no tiene código que ejecutar.

## Prácticas

Cada módulo tiene dos prácticas en su carpeta `practicas/`. Cada una trae un enunciado y unas comprobaciones al final. Las comprobaciones fallan hasta que escribes la función que piden. Las soluciones están en `practicas/soluciones/`: míralas cuando hayas intentado resolver la práctica.

```bash
uv run python 01-primer-programa/practicas/practica_1.py
```

## Pruebas

Las pruebas se ejecutan por carpeta, porque varias traen un paquete llamado `buzon`:

```bash
uv run pytest 05-programa-entregable/01-pytest/tests
```

Las carpetas con pruebas están listadas en la [guía del módulo 5](05-programa-entregable/README.md).

## Gasto de créditos

Ningún ejemplo de este repositorio llama a un modelo de IA, así que ninguno gasta créditos. Las pruebas usan sustitutos escritos a mano y nunca llaman a una API de pago.

Dos lecciones consultan la API pública de Open-Meteo, que necesita internet y no pide clave. La tienda de pruebas de la lección de reintentos vive en tu ordenador.

## La tienda de pruebas

`04-api-asincronia/02-reintentos/tienda_local.py` es una tienda local que falla cuando quiere. Ejecútala en una terminal aparte y déjala abierta. Las lecciones de reintentos, asincronía, generadores y registro la usan.

```bash
uv run python 04-api-asincronia/02-reintentos/tienda_local.py
```

## Líneas que fallan a propósito

Algunos scripts del curso terminaban con una línea que provocaba un error para mostrarlo en clase. Aquí esa línea se ha quitado, para que todos los scripts terminen bien al ejecutarlos.

## Configuración

El fichero `.env.example` muestra las variables que lee el programa, como `BUZON_CLAVE_API`. Cópialo a `.env` y rellena los valores que pida una lección. El fichero `.env` no se sube al repositorio.

## Comprobación automática

El flujo `comprobar` de `.github/workflows/` instala las dependencias, descarga los datos, ejecuta las lecciones y las soluciones, y lanza las pruebas de cada carpeta.

## Licencia

Código publicado bajo licencia MIT. Consulta el fichero [LICENSE](LICENSE).
