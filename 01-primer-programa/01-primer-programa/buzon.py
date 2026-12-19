import csv

ruta = "datos/mensajes.csv"

with open(ruta, encoding="utf-8") as fichero:
    mensajes = list(csv.DictReader(fichero))

urgentes = []
for mensaje in mensajes:
    if mensaje["urgencia"] == "alta":
        urgentes.append(mensaje)

print(f"{len(urgentes)} de {len(mensajes)} mensajes corren prisa:")
for mensaje in urgentes:
    print(f"- {mensaje['texto']}")
