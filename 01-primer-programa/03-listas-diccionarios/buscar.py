import csv

with open("datos/mensajes.csv", encoding="utf-8") as fichero:
    mensajes = list(csv.DictReader(fichero))
with open("datos/pedidos.csv", encoding="utf-8") as fichero:
    pedidos = list(csv.DictReader(fichero))

pedidos_por_id = {}
for pedido in pedidos:
    pedidos_por_id[pedido["pedido_id"]] = pedido

for mensaje in mensajes[:6]:
    pedido = pedidos_por_id.get(mensaje["pedido_id"])
    if pedido is None:
        print(f"Mensaje {mensaje['mensaje_id']}: no cita ningún pedido")
    else:
        print(f"Mensaje {mensaje['mensaje_id']}: {pedido['cliente']}, {pedido['estado']}, {pedido['total']} €")
