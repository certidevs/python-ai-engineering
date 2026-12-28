import time

import httpx2

URL = "http://127.0.0.1:8010/chat"

inicio = time.perf_counter()
texto = httpx2.get(URL, timeout=30).raise_for_status().text
print("Entera:", texto)
print(f"{time.perf_counter() - inicio:.1f} s con la pantalla vacía\n")

inicio = time.perf_counter()
primero = None
print("A trozos: ", end="")
with httpx2.stream("GET", URL, timeout=30) as respuesta:
    respuesta.raise_for_status()
    for trozo in respuesta.iter_text():
        primero = primero or time.perf_counter() - inicio
        print(trozo, end="", flush=True)
total = time.perf_counter() - inicio
print(f"\n{primero:.1f} s hasta la primera palabra y {total:.1f} s en total")
