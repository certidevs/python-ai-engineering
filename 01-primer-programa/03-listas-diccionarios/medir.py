import csv
import time

with open("datos/pedidos.csv", encoding="utf-8") as fichero:
    pedidos = list(csv.DictReader(fichero))

pedidos_por_id = {}
for pedido in pedidos:
    pedidos_por_id[pedido["pedido_id"]] = pedido

VECES = 1000

inicio = time.perf_counter()
for _ in range(VECES):
    for pedido in pedidos:
        if pedido["pedido_id"] == "56240":
            break
con_lista = (time.perf_counter() - inicio) / VECES

inicio = time.perf_counter()
for _ in range(VECES):
    pedido = pedidos_por_id["56240"]
con_diccionario = (time.perf_counter() - inicio) / VECES

print(f"Con la lista:       {con_lista * 1_000_000:.2f} microsegundos")
print(f"Con el diccionario: {con_diccionario * 1_000_000:.2f} microsegundos")
