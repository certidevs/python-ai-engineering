# Chuleta: texto, listas, diccionarios y bucles

## Texto

| Qué quieres | Cómo | Ejemplo |
|---|---|---|
| Quitar espacios y pasar a minúsculas | `texto.strip().lower()` | `"  Hola "` da `"hola"` |
| Comprobar si contiene una palabra | `"urgente" in texto` | `True` o `False` |
| Partir por espacios | `texto.split()` | `"a b"` da `["a", "b"]` |
| Unir una lista con un separador | `", ".join(lista)` | `["a", "b"]` da `"a, b"` |
| Sustituir un trozo | `texto.replace("x", "y")` | |
| Meter valores en un texto | `f"{nombre}: {total}"` | `"Ana: 3"` |
| Redondear un decimal | `round(valor, 1)` | `round(72.46, 1)` da `72.5` |

## Condiciones

| Qué quieres | Cómo |
|---|---|
| Elegir entre varios casos | `if ... elif ... else` |
| Combinar condiciones | `and`, `or`, `not` |
| Comprobar si una lista está vacía | `if not lista:` |

## Listas

| Qué quieres | Cómo |
|---|---|
| Primer y último elemento | `lista[0]` y `lista[-1]` |
| Un trozo | `lista[1:3]` (la posición 3 no entra) |
| Añadir al final | `lista.append(x)` |
| Cuántos elementos | `len(lista)` |
| Sumar números | `sum(numeros)` |
| Ordenar sin tocar la original | `sorted(lista)` |

## Diccionarios

| Qué quieres | Cómo |
|---|---|
| Leer con valor por defecto | `d.get("clave", 0)` |
| Comprobar si existe una clave | `"clave" in d` |
| Recorrer clave y valor | `for clave, valor in d.items():` |
| Contar a mano | `d[clave] = d.get(clave, 0) + 1` |
| Leer sin valor por defecto | `d["clave"]` lanza `KeyError` si no existe |

## Bucles y comprensiones

| Qué quieres | Cómo |
|---|---|
| Número y elemento a la vez | `for i, x in enumerate(lista, start=1):` |
| Recorrer dos listas juntas | `for a, b in zip(xs, ys):` |
| Números del 0 al 2 | `range(3)` |
| Filtrar una lista | `[x for x in lista if x > 3]` |
| Diccionario por comprensión | `{p["id"]: p for p in pedidos}` |
| Contar por grupos | `Counter(categorias).most_common(2)` |
| Ordenar por un criterio | `sorted(mensajes, key=lambda m: m["fecha"], reverse=True)` |
| Quitar elementos | `lista = [x for x in lista if x != malo]` |

No borres elementos de la lista que estás recorriendo con `for`. Construye una lista nueva con una comprensión.

## Ficheros

| Qué quieres | Cómo |
|---|---|
| Leer un texto entero | `Path("datos/x.txt").read_text(encoding="utf-8")` |
| Recorrer un CSV con cabecera | `with open(ruta, encoding="utf-8", newline="") as f:` y luego `for fila in csv.DictReader(f):` |
| Escribir un texto | `Path(ruta).write_text(texto, encoding="utf-8")` |
