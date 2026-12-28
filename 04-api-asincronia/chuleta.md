# Chuleta: HTTP, reintentos, asincronía y generadores

## HTTP con httpx2

| Qué quieres | Cómo |
|---|---|
| Pedir una URL | `httpx2.get(url, timeout=10)` |
| Lanzar error si el estado es malo | `respuesta.raise_for_status()` lanza `httpx2.HTTPStatusError` |
| Leer el cuerpo como JSON | `respuesta.json()` |
| Enviar datos en JSON | `httpx2.post(url, json=datos, timeout=10)` |
| Reutilizar la conexión | `with httpx2.Client(timeout=10) as cliente:` |
| Capturar fallos de red | `except httpx2.RequestError:` (incluye los tiempos de espera) |
| Probar sin red | `httpx2.MockTransport(manejador)` con una función que devuelve la respuesta falsa |

## Reintentos

| Qué quieres | Cómo |
|---|---|
| Repetir una función | `@retry(stop=stop_after_attempt(3), wait=wait_exponential(max=10))` con `tenacity` |
| Repetir solo algunos errores | `retry=retry_if_exception(...)` con una función que decida |
| Qué repetir | Errores de red, 429 y 5xx. Un 404 o un dato mal escrito no se repiten |

## Asincronía

| Qué quieres | Cómo |
|---|---|
| Arrancar el programa asíncrono | `asyncio.run(principal())` |
| Esperar varias tareas a la vez | `resultados = await asyncio.gather(*(pedir(u) for u in urls))` |
| Limitar las simultáneas | `limite = asyncio.Semaphore(5)` y luego `async with limite:` |
| Agrupar tareas | `async with asyncio.TaskGroup() as grupo:` |
| Tratar varios errores a la vez | `except* httpx2.HTTPError as grupo:` |
| Cliente asíncrono | `async with httpx2.AsyncClient(timeout=10) as cliente:` |

Una corrutina sin `await` no se ejecuta. Python avisa con un `RuntimeWarning`.

## Generadores

| Qué quieres | Cómo |
|---|---|
| Entregar un valor y pausar | `yield valor` |
| Generador de una sola línea | `(linea.strip() for linea in f)` |
| Leer una respuesta en trozos | `with httpx2.stream("GET", url) as respuesta:` y luego `for trozo in respuesta.iter_text():` |
| Pasar a lista | `list(generador)`, solo si cabe en memoria |

Un generador se recorre una sola vez. Cuando se agota, un segundo `for` no da nada.
